# Implementation Task

## Objective
Add a minimal Python program that displays the string **"bnj"** on the screen, satisfying the Jira ticket KAN-1.

## Context
The repository currently contains no Python script that outputs “bnj”. The ticket requires a standalone program that runs without errors and prints the specified content.

## Requirements
- Create a Python script that prints the literal string `bnj` to standard output.
- Ensure the script can be executed directly (`python print_bnj.py`).
- Provide a unit test that verifies the script outputs `bnj` followed by a newline.

## Implementation
1. **Create the script**  
   Add a new file `src/print_bnj.py` with the following content:
   ```python
   # src/print_bnj.py
   def main() -> None:
       """Print the required content to the console."""
       print("bnj")

   if __name__ == "__main__":
       main()
   ```

2. **Add a test**  
   Create a test file `tests/test_print_bnj.py`:
   ```python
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
       assert result.stdout.strip() == "bnj"
   ```

3. **Ensure test discovery**  
   If the project uses `pytest`, no additional configuration is needed. If it uses another framework, adjust the test file location accordingly.

## Acceptance Criteria
- Running `python src/print_bnj.py` outputs `bnj` to the console.
- The test `tests/test_print_bnj.py` passes, confirming the output is exactly `bnj` (case‑sensitive, no extra whitespace).

## Validation
1. Execute the script manually:
   ```bash
   python src/print_bnj.py
   ```
   Verify the console shows:
   ```
   bnj
   ```
2. Run the test suite:
   ```bash
   pytest
   ```
   Confirm that `test_print_bnj_output` passes without errors.

## Final Report
Implemented a simple Python program `src/print_bnj.py` that prints “bnj” and added a corresponding unit test `tests/test_print_bnj.py`. All acceptance criteria are satisfied.