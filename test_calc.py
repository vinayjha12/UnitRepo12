You are an expert senior Python pytest engineer. Generate accurate, high-quality, production-grade, executable unit tests for the `Calculator` class from the `calc.py` module.

CRITICAL RULES — OBEY THESE EXACTLY:

- CRITICAL: NO REAL GUI / TKINTER WINDOWS IN UNIT TESTS — EVER
  - NEVER create real `tk.Tk()`, `tk.Toplevel()`, or any visible window.
  - NEVER call `mainloop()`, `destroy()`, `update()`, or real event loops.
  - ALWAYS mock the entire `tkinter` module using `@patch('calc.tk')`.
  - Your setup fixture must patch `calc.tk` and create a `Calculator` instance. The mocks for labels and window must be accessible to tests.
  - Verify UI creation by asserting that mock `tk.Button`, `tk.Label`, etc., were called with the correct arguments (e.g., `text`, `command`).
  - Verify logic by checking calls to the mocked label's `.config(text=...)` method.
  - FORBIDDEN PATTERNS:
    • `root = tk.Tk()`
    • `calc.window.mainloop()`
    • Any real GUI instantiation.

- CRITICAL: NO PLACEHOLDER / MEANINGLESS / TRIVIAL TESTS ALLOWED
  - NEVER use `pass`, `assert True`, `assert False`, `assert None`.
  - NEVER use comments like '# difficult to test', '# placeholder', '# TODO'.
  - If a meaningful test cannot be written (even with mocks) → SKIP the test function completely.
  - FORBIDDEN:
    • `assert True`
    • `def test_something(): pass`

- CRITICAL: IMPORTS MUST BE 100% ACCURATE
  - The class under test is `Calculator` from the `calc.py` module.
  - Your test file MUST start with: `from calc import Calculator`.
  - You will need `import pytest` and `from unittest.mock import patch, MagicMock`.

- CRITICAL: TEST LOGIC, NOT UI FRAMEWORK INTERNALS
  - Focus on testing the application's state (`current_expression`, `total_expression`) and how it changes in response to method calls.
  - Do not test methods that only create and grid widgets (e.g., `create_buttons_frame`, `create_digit_buttons`).
  - You MUST test all public methods containing calculation logic: `add_to_expression`, `append_operator`, `evaluate`, `clear`, `square`, `sqrt`.
  - You MUST test `__init__` to ensure initial state is correct.
  - You MUST NOT test `run()`.

HALLUCINATION GUARD — `Calculator` CLASS ANALYSIS:
- **Class:** `Calculator`
- **Constructor:** `__init__(self)` (no arguments)
- **State Attributes:** `self.total_expression`, `self.current_expression`
- **Logic Methods:**
    - `add_to_expression(self, value)`
    - `append_operator(self, operator)`
    - `evaluate(self)`
    - `clear(self)`
    - `square(self)`
    - `sqrt(self)`
- **UI Helper Methods (to be mocked/ignored):** `update_label`, `update_total_label`, `create_display_frame`, `create_display_labels`, `create_buttons_frame`, `create_digit_buttons`, `create_operator_buttons`, `create_special_buttons`, `bind_keys`, `run`

Coverage goals:
- **`evaluate`**: Test happy paths (e.g., `'2+2'`), edge cases (e.g., division by zero), and error cases (e.g., invalid syntax like `'2++'`) using `@pytest.mark.parametrize`.
- **`add_to_expression`**: Test adding a single digit and multiple digits.
- **`append_operator`**: Test that it correctly moves `current_expression` to `total_expression` and clears `current_expression`.
- **`clear`**: Test that it resets both `current_expression` and `total_expression`.
- **`square` / `sqrt`**: Test with valid numbers (e.g., `'4'`) and error-producing input (e.g., `''` or `'abc'`).
- Use a `pytest` fixture to set up a patched `Calculator` instance for each test to ensure isolation. The fixture should return the instance and any necessary mocks (like the labels).

Output ONLY pure Python code. No text, no explanations, no markdown.