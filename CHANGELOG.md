# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2025-10-28

### Added
- Initial release of Terminal Notepad
- Terminal-based text editor with full mouse support
- Auto-save functionality (saves every 2 seconds to `~/.terminal-notepad/scratch.txt`)
- Enhanced text selection features:
  - Single click to position cursor
  - Double-click to select word
  - Triple-click to select line
  - Click and drag to select text
- Cross-platform keyboard shortcuts:
  - Cmd/Ctrl+A for select all
  - Cmd/Ctrl+C/X/V for copy/cut/paste
  - Cmd/Ctrl+Z for undo, Cmd/Ctrl+Shift+Z (Mac) or Cmd/Ctrl+Y (Windows/Linux) for redo
  - Ctrl+S for manual save
  - Ctrl+Q or Escape to quit
- Real-time status bar showing:
  - Current cursor position (line and column)
  - Total lines, words, and characters
  - Save file location
- Syntax highlighting with Monokai theme
- Line numbers
- Mouse wheel scrolling support
- Works on macOS, Linux, and Windows

### Technical Details
- Built with Python 3.8+ and Textual framework
- Single dependency: textual>=0.47.0
- Available via PyPI, Homebrew, and direct installation

[0.1.0]: https://github.com/iishyfishyy/tnote/releases/tag/v0.1.0
