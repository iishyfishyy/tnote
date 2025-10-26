# Terminal Notepad

A simple, lightweight terminal-based text editor for quick note-taking and text editing in your terminal. Perfect for drafting prompts, taking quick notes, or editing text with a mouse-enabled, user-friendly interface.

## Features

- Full mouse support (click to position cursor, double-click to select word, triple-click to select line)
- Line numbers
- Status bar showing cursor position, line/word/char counts
- Auto-save to `~/.terminal-notepad/scratch.txt`
- Built-in undo/redo support
- Standard keyboard shortcuts (Cmd on Mac, Ctrl on Linux/Windows)
- Selection with backspace/delete support
- Cross-platform (macOS, Linux, Windows)

## Installation

1. Navigate to this directory:
   ```bash
   cd /Users/ishan/Documents/apps/terminal-notepad
   ```

2. The virtual environment and dependencies are already set up. To make the `tnote` command available globally, add this directory to your PATH:

   **For bash** (add to `~/.bashrc` or `~/.bash_profile`):
   ```bash
   export PATH="$PATH:/Users/ishan/Documents/apps/terminal-notepad"
   ```

   **For zsh** (add to `~/.zshrc`):
   ```bash
   export PATH="$PATH:/Users/ishan/Documents/apps/terminal-notepad"
   ```

3. Reload your shell configuration:
   ```bash
   source ~/.zshrc  # or source ~/.bashrc
   ```

   Or create a symlink to a directory already in your PATH:
   ```bash
   ln -s /Users/ishan/Documents/apps/terminal-notepad/tnote /usr/local/bin/tnote
   ```

## Usage

Simply run:
```bash
./tnote
```

Or if you added it to your PATH:
```bash
tnote
```

## Keyboard Shortcuts

### Text Editing (Built-in)
- **Cmd/Ctrl+A**: Select all
- **Cmd/Ctrl+C**: Copy
- **Cmd/Ctrl+X**: Cut
- **Cmd/Ctrl+V**: Paste
- **Cmd/Ctrl+Z**: Undo
- **Cmd/Ctrl+Shift+Z** (Mac) or **Cmd/Ctrl+Y** (Linux/Windows): Redo

### Application Control
- **Ctrl+Q** or **Escape**: Save and quit
- **Ctrl+S**: Manually save (auto-saves every 2 seconds anyway)

### Navigation & Selection
- **Arrow keys**: Move cursor
- **Home/End**: Jump to start/end of line
- **Cmd/Ctrl+Home/End**: Jump to start/end of document
- **Page Up/Page Down**: Scroll by page
- **Mouse click**: Position cursor anywhere
- **Double-click**: Select word under cursor
- **Triple-click**: Select entire line
- **Backspace/Delete**: Delete selected text (works with Cmd/Ctrl+A)

## Auto-Save

Your text is automatically saved every 2 seconds to:
```
~/.terminal-notepad/scratch.txt
```

This file persists between sessions, so you can close and reopen the notepad without losing your work.

## Requirements

- Python 3.8 or higher
- Works on macOS, Linux, and Windows

## Dependencies

- textual >= 0.47.0 (installed in the virtual environment)
