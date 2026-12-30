# Lab 03 – Assertions and Test Organization

This lab explores different assertion techniques and ways to organize automated tests using Python and pytest. It covers collection comparisons, test classes, markers, skipping tests, expected failures, and project-wide pytest configuration.

## Topics Covered

- Using assertions to test collections such as lists, dictionaries, and sets.
- Comparing floating-point numbers using `pytest.approx`.
- Grouping related test functions into test classes.
- Using custom pytest markers to categorize tests.
- Running selected tests using markers and test classes.
- Skipping tests using `skip` and `skipif`.
- Marking expected failures using `xfail`.
- Configuring pytest with `pytest.ini`.
- Using strict markers to detect undeclared markers.

## Files Included

- `shopping.py` – Contains the ShoppingCart class and its methods.
- `test_collections.py` – Tests list, dictionary, and set operations.
- `test_floats.py` – Demonstrates approximate floating-point comparisons.
- `test_shopping.py` – Tests ShoppingCart functionality using a test class.
- `test_markers.py` – Demonstrates custom pytest markers.
- `test_skips.py` – Demonstrates skipping tests.
- `test_conditional.py` – Tests conditional skipping based on system conditions.
- `test_xfail.py` – Demonstrates expected failures using xfail.
- `test_strict.py` – Demonstrates how strict markers detect undeclared markers.
- `pytest.ini` – Contains project-wide pytest configuration and registered markers.

## How to Run

Run all tests:

`pytest -v`

Run a specific test file:

`pytest test_collections.py -v`

Run a specific test class:

`pytest test_shopping.py::TestShoppingCart -v`

Run tests with a specific marker:

`pytest -m smoke -v`

Exclude slow tests:

`pytest -m "not slow" -v`

Run tests with multiple markers:

`pytest -m "smoke or regression" -v`

Run the strict-marker demonstration:

`pytest test_strict.py 2>&1 | grep -i "unknown\|error" | head -2 || echo "strict-markers caught the undeclared marker"`

Run tests with print statements displayed:

`pytest -s`

Note: test_strict.py intentionally uses an undeclared marker to demonstrate how --strict-markers detects configuration errors. Its collection error is expected.

## Sample Output

When running `pytest test_collections.py -v`, the terminal displays output:

```text
test_collections.py::test_list_equality PASSED
test_collections.py::test_list_contents PASSED
test_collections.py::test_dict_equality PASSED
test_collections.py::test_set_operations PASSED

========================= 4 passed in 0.01s =========================
```

This indicates that all four collection tests passed successfully.

## Expected Output

- Collection assertions pass when the actual and expected values match.
- Floating-point comparisons work correctly using `pytest.approx`.
- Tests are organized and executed successfully within test classes.
- Registered markers allow selective test execution.
- Skipped tests appear as `SKIPPED`.
- Expected failures appear as `XFAIL`, while unexpected passes may appear as `XPASS`.
- The pytest configuration apply the specified settings automatically.