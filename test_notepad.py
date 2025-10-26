#!/usr/bin/env python3
"""
Simple test to verify the notepad application works correctly
"""
import sys
from pathlib import Path

def test_imports():
    """Test that all required modules can be imported."""
    try:
        from textual.app import App
        from textual.widgets import TextArea, Footer, Header
        import notepad
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        return False

def test_save_directory():
    """Test that save directory can be created."""
    try:
        save_dir = Path.home() / ".terminal-notepad"
        save_dir.mkdir(parents=True, exist_ok=True)
        save_file = save_dir / "scratch.txt"

        # Test write
        save_file.write_text("Test content")

        # Test read
        content = save_file.read_text()
        assert content == "Test content", "Content mismatch"

        print(f"✓ Save directory works: {save_dir}")
        return True
    except Exception as e:
        print(f"✗ Save directory test failed: {e}")
        return False

def test_app_creation():
    """Test that the app can be instantiated."""
    try:
        import notepad
        app = notepad.NotepadApp()
        print("✓ App instantiation successful")
        return True
    except Exception as e:
        print(f"✗ App creation failed: {e}")
        return False

def main():
    """Run all tests."""
    print("Running Terminal Notepad tests...\n")

    tests = [
        test_imports,
        test_save_directory,
        test_app_creation,
    ]

    results = [test() for test in tests]

    print(f"\n{'='*50}")
    if all(results):
        print("All tests passed! ✓")
        print("\nYou can now run the notepad with:")
        print("  ./tnote")
        print("\nOr add it to your PATH for global access.")
        return 0
    else:
        print("Some tests failed ✗")
        return 1

if __name__ == "__main__":
    sys.exit(main())
