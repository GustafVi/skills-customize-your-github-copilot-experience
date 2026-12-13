# 📘 Assignment: Testing Python Functions with pytest

## 🎯 Objective

Learn to verify Python functions with pytest by writing assertions, testing multiple inputs, and checking expected errors.

## 📝 Tasks

### 🛠️ Write Basic Unit Tests

#### Description
Create a test file for the functions in `starter-code.py` and verify their normal behavior.

#### Requirements
Completed program should:

- Import the functions from `starter-code.py`.
- Create a test file named `test_starter_code.py`.
- Use pytest assertions to check expected return values.
- Test both `calculate_total()` and `format_name()`.
- Run the test suite with `pytest`.

### 🛠️ Test Multiple Inputs

#### Description
Use pytest parametrization to check several input and output combinations without repeating test code.

#### Requirements
Completed program should:

- Use the `@pytest.mark.parametrize` decorator.
- Test at least three input combinations for `calculate_total()`.
- Include a test case for an empty list.
- Verify that each test uses the expected result.

### 🛠️ Test Expected Errors

#### Description
Write tests that confirm `divide()` raises an error for invalid input.

#### Requirements
Completed program should:

- Use `pytest.raises()` to test division by zero.
- Verify that a `ZeroDivisionError` is raised.
- Add a test that confirms valid division returns the expected result.
