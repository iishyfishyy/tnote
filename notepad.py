#!/usr/bin/env python3
"""
Terminal Notepad - A simple terminal-based text editor
"""
import os
import sys
from pathlib import Path
from datetime import datetime

from textual.app import App, ComposeResult
from textual.widgets import TextArea, Footer, Header
from textual.binding import Binding
from textual.containers import Container
from textual.reactive import reactive
from textual import on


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
        Binding("ctrl+c", "quit", "Quit", show=False, priority=True),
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
        yield TextArea(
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
