#!/bin/bash

# Terminal Notepad Installation Script
# This script helps you install the terminal notepad for easy global access

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TNOTE_PATH="$SCRIPT_DIR/tnote"

echo "Terminal Notepad Installation"
echo "=============================="
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Check if virtual environment exists
if [ ! -d "$SCRIPT_DIR/venv" ]; then
    echo ""
    echo "Setting up virtual environment..."
    python3 -m venv "$SCRIPT_DIR/venv"
    echo "✓ Virtual environment created"
fi

# Install dependencies
if [ ! -f "$SCRIPT_DIR/venv/bin/python" ]; then
    echo "Error: Virtual environment setup failed"
    exit 1
fi

echo ""
echo "Installing dependencies..."
"$SCRIPT_DIR/venv/bin/pip" install -q -r "$SCRIPT_DIR/requirements.txt"
echo "✓ Dependencies installed"

# Make scripts executable
chmod +x "$SCRIPT_DIR/tnote"
chmod +x "$SCRIPT_DIR/notepad.py"
chmod +x "$SCRIPT_DIR/test_notepad.py"

echo ""
echo "Running tests..."
if "$SCRIPT_DIR/venv/bin/python" "$SCRIPT_DIR/test_notepad.py"; then
    echo ""
    echo "=============================="
    echo "Installation Complete!"
    echo "=============================="
    echo ""
    echo "You can now run the notepad with:"
    echo "  $TNOTE_PATH"
    echo ""
    echo "To make it available globally, choose one of these options:"
    echo ""
    echo "Option 1: Add to PATH (recommended)"
    echo "  Add this line to your ~/.zshrc or ~/.bashrc:"
    echo "    export PATH=\"\$PATH:$SCRIPT_DIR\""
    echo "  Then reload: source ~/.zshrc"
    echo ""
    echo "Option 2: Create a symlink"
    echo "  sudo ln -s $TNOTE_PATH /usr/local/bin/tnote"
    echo ""
    echo "After setup, you can run 'tnote' from anywhere!"
else
    echo ""
    echo "Installation failed - tests did not pass"
    exit 1
fi
