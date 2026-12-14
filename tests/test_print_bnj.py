# tests/test_print_bnj.py
import subprocess
import sys
import os

def test_print_bnj_output():
    """Verify that the script prints 'bnj'."""
    script_path = os.path.join(os.path.dirname(__file__), "..", "src", "print_bnj.py")
    result = subprocess.run(
        [sys.executable, script_path],
        capture_output=True,
        text=True,
        check=True
    )
    assert result.stdout == "bnj\n"
