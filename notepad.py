#!/usr/bin/env python3
"""
Terminal Notepad - A simple terminal-based text editor
"""
__version__ = "0.1.0"

import os
import sys
from pathlib import Path
from datetime import datetime

from textual.app import App, ComposeResult
from textual.widgets import TextArea, Footer, Header
from textual.binding import Binding
from textual.containers import Container
from textual.reactive import reactive
from textual import on, events
import re


class EnhancedTextArea(TextArea):
    """TextArea with enhanced selection features."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._last_click_time = 0
        self._last_click_pos = None
        self._click_count = 0

    def on_key(self, event: events.Key) -> None:
        """Handle key events for better selection support."""
        # Check for Cmd/Ctrl shortcuts (both Mac and Windows/Linux)
        # In Textual, modifiers are part of the key string
        key_lower = event.key.lower()
        if key_lower in ('ctrl+a', 'cmd+a'):
            # Select all text (Cmd+A on Mac, Ctrl+A on Windows/Linux)
            self.select_all()
            event.prevent_default()
            event.stop()
            return
        # Let copy (c), cut (x), paste (v) pass through to TextArea's default handlers

        # Handle backspace and delete for selections
        if event.key in ("backspace", "delete"):
            if self.selection.end != self.selection.start:
                # There's a selection, delete it
                self.delete_selection()
                event.prevent_default()
                event.stop()
                return

        # For other keys, let the event pass through naturally to TextArea

    def delete_selection(self) -> None:
        """Delete the currently selected text."""
        if self.selection.end == self.selection.start:
            return

        # Replace selection with empty string
        self.replace("", self.selection.start, self.selection.end)

    def on_click(self, event: events.Click) -> None:
        """Handle mouse clicks for multi-click selection."""
        import time

        current_time = time.time()
        current_pos = (event.x, event.y)

        # Check if this is a multi-click (within 0.5 seconds)
        if (current_time - self._last_click_time < 0.5 and
            self._last_click_pos == current_pos):
            self._click_count += 1
        else:
            self._click_count = 1

        self._last_click_time = current_time
        self._last_click_pos = current_pos

        # Handle based on click count
        if self._click_count == 2:
            # Double-click: select word
            self._select_word_at_cursor()
            event.prevent_default()
            event.stop()
        elif self._click_count == 3:
            # Triple-click: select line
            self._select_line_at_cursor()
            event.prevent_default()
            event.stop()
        # Single clicks: let event pass through naturally to TextArea

    def _select_word_at_cursor(self) -> None:
        """Select the word at the current cursor position."""
        row, col = self.cursor_location
        line = self.document.get_line(row)

        if not line or col >= len(line):
            return

        # Find word boundaries
        # A word is defined as continuous alphanumeric characters or underscores
        word_pattern = r'\w+'

        # Find all words in the line
        for match in re.finditer(word_pattern, line):
            if match.start() <= col < match.end():
                # Found the word under cursor
                start_pos = (row, match.start())
                end_pos = (row, match.end())
                self.selection = self.selection.__class__(start_pos, end_pos)
                break

    def _select_line_at_cursor(self) -> None:
        """Select the entire line at the current cursor position."""
        row, col = self.cursor_location
        line = self.document.get_line(row)

        # Select from start of line to end of line
        start_pos = (row, 0)
        end_pos = (row, len(line))
        self.selection = self.selection.__class__(start_pos, end_pos)


class NotepadApp(App):
    """A simple terminal-based notepad application."""

    CSS = """
    Screen {
        background: $surface;
    }

    #text-area {
        border: none;
        height: 1fr;
    }

    #status-bar {
        dock: bottom;
        height: 1;
        background: $accent;
        color: $text;
        padding: 0 1;
    }
    """

    BINDINGS = [
        Binding("ctrl+q", "quit", "Quit", priority=True),
        Binding("escape", "quit", "Quit", show=False),
        Binding("ctrl+s", "save", "Save", show=False),
    ]

    # Reactive status bar content
    status_text = reactive("")

    def __init__(self):
        super().__init__()
        self.save_file = self._get_save_file_path()
        self.last_save_time = None
        self._ensure_save_directory()

    def _get_save_file_path(self) -> Path:
        """Get the path for the auto-save file."""
        home = Path.home()
        save_dir = home / ".terminal-notepad"
        return save_dir / "scratch.txt"

    def _ensure_save_directory(self):
        """Ensure the save directory exists."""
        self.save_file.parent.mkdir(parents=True, exist_ok=True)

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        # Load existing content if available
        initial_text = ""
        if self.save_file.exists():
            try:
                initial_text = self.save_file.read_text()
            except Exception as e:
                initial_text = f"# Error loading saved content: {e}\n\n"

        yield Header()
        yield EnhancedTextArea(
            initial_text,
            id="text-area",
            language="markdown",
            theme="monokai",
            show_line_numbers=True,
        )
        yield Footer()

    def on_mount(self) -> None:
        """Called when the app is mounted."""
        self.title = "Terminal Notepad"
        self.sub_title = str(self.save_file)
        self._update_status()

        # Set up auto-save timer (save every 2 seconds after changes)
        self.set_interval(2, self._auto_save)

    @on(TextArea.Changed)
    def on_text_changed(self, event: TextArea.Changed) -> None:
        """Handle text changes to update status bar."""
        self._update_status()

    def _update_status(self) -> None:
        """Update the status bar with current editor state."""
        text_area = self.query_one("#text-area", TextArea)

        # Get cursor position
        cursor_row, cursor_col = text_area.cursor_location

        # Get text stats
        text = text_area.text
        char_count = len(text)
        word_count = len(text.split())
        line_count = text.count('\n') + 1 if text else 0

        # Format status
        self.sub_title = (
            f"Ln {cursor_row + 1}, Col {cursor_col + 1} | "
            f"Lines: {line_count} | "
            f"Words: {word_count} | "
            f"Chars: {char_count} | "
            f"File: {self.save_file}"
        )

    def _auto_save(self) -> None:
        """Auto-save the current content."""
        text_area = self.query_one("#text-area", TextArea)
        content = text_area.text

        try:
            self.save_file.write_text(content)
            self.last_save_time = datetime.now()
        except Exception as e:
            self.notify(f"Auto-save failed: {e}", severity="error")

    def action_save(self) -> None:
        """Manually save the current content."""
        self._auto_save()
        self.notify(f"Saved to {self.save_file}", severity="information")

    def action_quit(self) -> None:
        """Save and quit the application."""
        self._auto_save()
        self.exit()


def main():
    """Main entry point for the application."""
    app = NotepadApp()
    app.run()


if __name__ == "__main__":
    main()
