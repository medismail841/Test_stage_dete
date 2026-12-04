# tests/test_print_bnj.py
import subprocess
import sys
from pathlib import Path


def test_print_bnj_output(capsys):
    """Ensure the script prints 'bnj'."""
    # Run the module as a script
    result = subprocess.run(
        [sys.executable, "-m", "kanban_space.print_bnj"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == "bnj"
