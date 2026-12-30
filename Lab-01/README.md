# Lab 01 – Testing Fundamentals

This lab introduces automated software testing using Python and pytest. It covers writing test functions, checking program behavior with assertions, and understanding test results.

## Topics Covered

- Setting up Python and a virtual environment
- Installing and running pytest
- Writing basic test functions
- Using assertions to check expected results
- Understanding passing, failing, and skipped tests
- Reading pytest output and error messages
- Testing calculator functions
- Arrange, Act, Assert (AAA) pattern
- Testing expected exceptions using `pytest.raises()`

## Files Included

- `calculator.py` – Contains calculator functions.
- `test_calculator.py` – Tests calculator functions and expected exceptions.
- `test_first.py` – Demonstrates basic pytest test functions and assertions.
- `test_output.py` – Demonstrates displaying print output during testing.

## How to Run

Run all tests:

`pytest -v`

Run a specific test file:

`pytest test_first.py -v`

Show print statements:

`pytest -s`

## Sample Output

When running `pytest test_first.py -v`, the terminal display output:

```text
test_first.py::test_addition PASSED
test_first.py::test_string PASSED
test_first.py::test_list_length PASSED

============================== 3 passed in 0.01s ==============================
```

This indicates that all three test functions passed successfully.

## Key Concepts

- **Test Discovery:** pytest automatically finds files named `test_*.py`.
- **Assertion:** Checks whether an expected condition is true.
- **AAA Pattern:** Arrange, Act, Assert.
- **pytest.raises():** Checks whether code raises an expected exception.

## Expected Output

All tests pass successfully.