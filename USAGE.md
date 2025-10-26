# Terminal Notepad - Usage Guide

## Quick Start

```bash
# Run directly
./tnote

# Or after adding to PATH
tnote
```

## Interface Overview

```
┌─ Terminal Notepad ────────────────────────────────────────────────┐
│ Ln 1, Col 1 | Lines: 5 | Words: 23 | Chars: 156 | File: ~/.ter... │
├───────────────────────────────────────────────────────────────────┤
│  1 │ Your text appears here...                                    │
│  2 │ You can click anywhere to position the cursor                │
│  3 │ Line numbers are shown on the left                           │
│  4 │                                                               │
│  5 │ Auto-saves every 2 seconds!                                  │
│    │                                                               │
├───────────────────────────────────────────────────────────────────┤
│ ^Q Quit │ ^S Save                                                  │
└───────────────────────────────────────────────────────────────────┘
```

## Features in Detail

### Mouse Support
- **Single click** - Position cursor anywhere
- **Double-click** - Select word under cursor
- **Triple-click** - Select entire line
- **Click and drag** - Select text
- **Scroll** - Use mouse wheel or trackpad to scroll

### Keyboard Shortcuts

#### Text Selection & Editing (macOS)
- **Cmd+A** - Select all text
- **Cmd+C** - Copy selected text
- **Cmd+X** - Cut selected text
- **Cmd+V** - Paste from clipboard
- **Cmd+Z** - Undo last change
- **Cmd+Shift+Z** - Redo
- **Backspace/Delete** - Delete character or selected text (e.g., Cmd+A then Backspace deletes all)

#### Text Selection & Editing (Linux/Windows)
- **Ctrl+A** - Select all text
- **Ctrl+C** - Copy selected text
- **Ctrl+X** - Cut selected text
- **Ctrl+V** - Paste from clipboard
- **Ctrl+Z** - Undo last change
- **Ctrl+Y** - Redo
- **Backspace/Delete** - Delete character or selected text (e.g., Ctrl+A then Backspace deletes all)

#### Navigation
- **Arrow Keys** - Move cursor one character/line
- **Cmd/Ctrl+Left/Right** - Jump by word
- **Home/End** - Jump to start/end of line
- **Cmd/Ctrl+Home/End** - Jump to start/end of document
- **Page Up/Down** - Scroll by page

#### Application Control
- **Ctrl+Q** - Save and quit
- **Escape** - Save and quit (alternative)
- **Ctrl+S** - Manually save (auto-saves happen every 2 seconds)

### Auto-Save

Your content is automatically saved to `~/.terminal-notepad/scratch.txt`:
- Saves every 2 seconds while you type
- Saves when you quit the application
- Content persists between sessions
- No need to manually save (but Ctrl+S works if you want to)

### Status Bar

The status bar shows real-time information:
- **Ln X, Col Y** - Current cursor position
- **Lines** - Total number of lines
- **Words** - Word count
- **Chars** - Character count
- **File** - Path to auto-save file

### Text Selection Features

The notepad includes powerful text selection features:

**Keyboard Selection**:
- **Cmd/Ctrl+A** → Selects all text
- **Cmd/Ctrl+A** → **Backspace/Delete** → Deletes all text (clear the notepad)
- **Cmd/Ctrl+A** → **Cmd/Ctrl+C** → Copies all text to clipboard
- **Cmd/Ctrl+A** → **Cmd/Ctrl+X** → Cuts all text to clipboard

**Mouse Selection**:
- **Double-click on a word** → Selects that word
- **Triple-click on a line** → Selects the entire line
- **Click and drag** → Selects custom text range

**After Selecting Text**:
- Press **Backspace** or **Delete** to remove selected text
- Press **Cmd/Ctrl+C** to copy
- Press **Cmd/Ctrl+X** to cut
- Start typing to replace selected text

## Use Cases

### 1. Drafting Claude Code Prompts
```bash
tnote
# Type your prompt
# Cmd+A to select all
# Cmd+C to copy
# Ctrl+Q to quit
# Paste into Claude Code
```

### 2. Quick Notes
```bash
tnote
# Jot down ideas
# They're auto-saved
# Come back anytime
```

### 3. Scratch Pad
```bash
tnote
# Work on text
# Full editing capabilities
# No need to open a full IDE
```

## Tips & Tricks

1. **Multiple Sessions**: Each time you open `tnote`, it loads your previous content. To start fresh, clear the file first.

2. **Access Saved Content**: Your scratch file is at `~/.terminal-notepad/scratch.txt`. You can:
   ```bash
   cat ~/.terminal-notepad/scratch.txt
   ```

3. **Copy Saved Content**:
   ```bash
   pbcopy < ~/.terminal-notepad/scratch.txt  # macOS
   xclip -selection clipboard < ~/.terminal-notepad/scratch.txt  # Linux
   ```

4. **Clear Scratch Pad**:
   ```bash
   echo "" > ~/.terminal-notepad/scratch.txt
   ```

5. **Themes**: The notepad uses the Monokai theme for syntax highlighting. You can modify this in `notepad.py` if you prefer a different theme.

## Troubleshooting

### App won't start
```bash
# Check Python version (needs 3.8+)
python3 --version

# Reinstall dependencies
./venv/bin/pip install -r requirements.txt
```

### Can't find tnote command
```bash
# Make sure you've added to PATH or created symlink
# Run from the project directory:
./tnote
```

### Lost my text
```bash
# Check the auto-save file
cat ~/.terminal-notepad/scratch.txt
```

## Customization

Edit `notepad.py` to customize:
- **Theme**: Change `theme="monokai"` to another Textual theme
- **Auto-save interval**: Change `self.set_interval(2, ...)` (in seconds)
- **Line numbers**: Set `show_line_numbers=False` to hide
- **Save location**: Modify `_get_save_file_path()` method

## Platform-Specific Notes

### macOS
- Uses Cmd key for shortcuts
- Tested on macOS Monterey and later

### Linux
- Uses Ctrl key for shortcuts
- Requires terminal with mouse support (most modern terminals)

### Windows
- Uses Ctrl key for shortcuts
- Windows Terminal recommended
- PowerShell or Git Bash work well

Enjoy your terminal notepad!
