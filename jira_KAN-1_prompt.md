# Implementation Task

## Objective
Create a minimal Python program that displays the string **“bnj”** on the screen, satisfying the ambiguous Jira requirement.

## Context
The repository currently contains no Python script that outputs “bnj”. The task is to add a standalone script that can be executed directly from the command line.

## Requirements
- The program must be written in Python.
- When executed, it should print the exact text `bnj` followed by a newline.
- The script should be runnable with `python bnj_display.py`.
- No external dependencies or complex logic are required.

## Implementation
1. **Create the script**  
   Add a new file at the repository root named `bnj_display.py` with the following content:

   ```python
   # bnj_display.py
   """
   Simple script to display 'bnj' on the screen.
   """

   def main() -> None:
       """Print the required content."""
       print("bnj")

   if __name__ == "__main__":
       main()
   ```

2. **Add a basic test** (optional but recommended)  
   Create a test file `tests/test_bnj_display.py` to verify the output:

   ```python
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
   ```

   *If the repository already contains a `tests` directory, place the file there; otherwise create the directory.*

3. **Update `__init__` or packaging**  
   No changes to existing modules are required. The script is standalone.

## Acceptance Criteria
- Running `python bnj_display.py` outputs exactly `bnj` followed by a newline.
- The test `tests/test_bnj_display.py` passes, confirming correct behavior.
- No errors or exceptions occur during execution.

## Validation
1. Execute the script manually:
   ```bash
   python bnj_display.py
   ```
   Verify the console shows:
   ```
   bnj
   ```

2. Run the test suite (assuming `pytest` is used):
   ```bash
   pytest tests/test_bnj_display.py
   ```
   Ensure the test passes.

## Final Report
Implemented a minimal Python script `bnj_display.py` that prints “bnj” to the console, along with a corresponding test to validate its output. No existing project files were modified, and the new files are added in a straightforward, idiomatic manner.