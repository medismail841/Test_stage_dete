# Implementation Task

## Objective
Add a minimal Python program that displays the string “bnj” on the screen, satisfying the Jira ticket KAN-1.

## Context
The repository follows a standard Python package layout with a `src` directory for source code and a `tests` directory for unit tests. No existing functionality related to this task is present.

## Requirements
- Create a Python script that prints the literal string `bnj` to standard output.
- Ensure the script can be executed directly (`python -m kanban_space.print_bnj`).
- Add a unit test that verifies the output contains `bnj`.
- Use only standard library modules.

## Implementation
1. **Create the module**  
   Add a new file `src/kanban_space/print_bnj.py` with the following content:

   ```python
   # src/kanban_space/print_bnj.py
   """
   Simple script to display 'bnj' on the screen.
   """

   def main() -> None:
       """Print the required content."""
       print("bnj")

   if __name__ == "__main__":
       main()
   ```

2. **Add a test**  
   Create `tests/test_print_bnj.py`:

   ```python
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
   ```

3. **Update `__init__.py`**  
   Ensure `src/kanban_space/__init__.py` exists (create if missing) so the module is importable.

4. **Add to `setup.cfg` or `pyproject.toml`**  
   If the project uses `setuptools`, confirm that `src` is included in `packages`. No changes needed if already configured.

5. **Run tests**  
   Execute `pytest` to confirm the new test passes.

## Acceptance Criteria
- The script `kanban_space.print_bnj` runs without errors and prints `bnj` to stdout.
- The unit test `test_print_bnj_output` passes, confirming correct output.
- No other parts of the project are affected.

## Validation
1. Run the script manually:
   ```bash
   python -m kanban_space.print_bnj
   ```
   Expected output:
   ```
   bnj
   ```
2. Run the test suite:
   ```bash
   pytest tests/test_print_bnj.py
   ```
   Expected result: all tests pass.

## Final Report
Implemented a minimal Python program that prints “bnj” and added a corresponding unit test. All tests pass, fulfilling the Jira ticket requirements.