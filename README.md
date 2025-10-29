# Terminal Notepad

[![PyPI version](https://badge.fury.io/py/terminal-notepad.svg)](https://badge.fury.io/py/terminal-notepad)
[![Python](https://img.shields.io/pypi/pyversions/terminal-notepad.svg)](https://pypi.org/project/terminal-notepad/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A lightweight, mouse-enabled terminal text editor for quick notes and text editing. Perfect for drafting prompts, taking quick notes, or editing text without leaving your terminal.

## Features

- **Full mouse support** - Click to position cursor, double-click to select word, triple-click to select line
- **Auto-save** - Saves every 2 seconds to `~/.terminal-notepad/scratch.txt`
- **Line numbers** and syntax highlighting
- **Real-time status bar** - Shows cursor position, line/word/char counts
- **Standard shortcuts** - Cmd on Mac, Ctrl on Linux/Windows
- **Undo/redo support**
- **Cross-platform** - Works on macOS, Linux, and Windows

## Installation

### Option 1: Install via pip (Recommended)

```bash
pip install terminal-notepad
```

Or install with [pipx](https://pipx.pypa.io/) for an isolated environment:

```bash
pipx install terminal-notepad
```

### Option 2: Install via Homebrew (macOS/Linux)

```bash
brew install iishyfishyy/tap/tnote
```

### Option 3: Install from source

```bash
git clone https://github.com/iishyfishyy/tnote.git
cd tnote
./install.sh
```

Then add to your PATH or create a symlink:
```bash
# Add to PATH (add to ~/.zshrc or ~/.bashrc)
export PATH="$PATH:$(pwd)"

# OR create a symlink
ln -s $(pwd)/tnote /usr/local/bin/tnote
```

## Usage

Simply run:
```bash
tnote
```

Your text is automatically saved to `~/.terminal-notepad/scratch.txt` every 2 seconds and persists between sessions.

For detailed usage instructions, see [USAGE.md](USAGE.md).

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

## Requirements

- Python 3.8 or higher
- Works on macOS, Linux, and Windows

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Links

- [PyPI Package](https://pypi.org/project/terminal-notepad/)
- [GitHub Repository](https://github.com/iishyfishyy/tnote)
- [Issue Tracker](https://github.com/iishyfishyy/tnote/issues)
- [Detailed Usage Guide](USAGE.md)
