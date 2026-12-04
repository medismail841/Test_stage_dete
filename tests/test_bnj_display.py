# tests/test_bnj_display.py
import subprocess
import sys
import os


def test_bnj_output():
    """Ensure the script prints 'bnj'."""
    result = subprocess.run(
        [sys.executable, os.path.join(os.path.dirname(__file__), "..", "bnj_display.py")],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == "bnj"
