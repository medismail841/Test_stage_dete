# tests/test_display_bnj.py
import io
import sys
from contextlib import redirect_stdout

from display_bnj import display_bnj


def test_display_bnj_output():
    """Ensure display_bnj prints 'bnj' followed by a newline."""
    buf = io.StringIO()
    with redirect_stdout(buf):
        display_bnj()
    output = buf.getvalue()
    assert output == "bnj\n"
