# Lab 05 – Parameterized Testing

This lab introduces parameterized testing in Python using pytest. It demonstrates how to run one test function with multiple input values, create readable test case IDs, parameterize fixtures, and use external JSON and CSV files for data-driven testing.

## Topics Covered

- Parameterizing tests using `@pytest.mark.parametrize`
- Testing multiple inputs using lists and tuples
- Combining parameters using stacked decorators
- Creating readable test IDs with `ids=` and `pytest.param`
- Marking expected failures using `pytest.mark.xfail`
- Parameterizing fixtures using `params=`
- Loading test data from external JSON and CSV files
- Running data-driven tests with pytest

## Files Included

- `discount.py` – Contains discount calculation functions.
- `mathutils.py` – Contains mathematical utility functions.
- `validate.py` – Contains validation functions.
- `test_browsers.py` – Demonstrates parameterized browser testing.
- `test_csv_driven.py` – Demonstrates loading test cases from CSV files.
- `test_custom_ids.py` – Demonstrates custom IDs for parameterized test cases.
- `test_data_driven.py` – Demonstrates data-driven testing using external files.
- `test_default_ids.py` – Demonstrates pytest's automatically generated test IDs.
- `test_discount_errors.py` – Tests discount-related errors.
- `test_discount.py` – Tests discount calculation using multiple inputs.
- `test_factorial.py` – Tests factorial calculations with parameterized inputs.
- `test_multi.py` – Demonstrates testing multiple parameters together.
- `test_param_fixture.py` – Demonstrates parameterized fixtures.
- `test_param_ids.py` – Demonstrates readable test IDs using `pytest.param`.
- `test_param_marks.py` – Demonstrates marking individual test cases, including expected failures.
- `test_param.py` – Demonstrates basic parameterized testing.
- `test_cases.json` – Contains external test data in JSON format.
- `logins.csv` – Contains external test data in CSV format.

## How to Run

Run all tests:

`pytest -v`

Run a specific test file:

`pytest test_param.py -v`

Run parameterized tests with custom IDs:

`pytest test_param_ids.py -v`

Run parameterized fixture tests:

`pytest test_param_fixture.py -v -s`

Run data-driven tests:

`pytest test_data_driven.py -v`

Run CSV-driven tests:

`pytest test_csv_driven.py -v`

Show print statements during testing:

`pytest -s`

## Sample Output

Output when running `pytest test_param_ids.py -v`:

```text
test_param_ids.py::test_discount[no_discount] PASSED
test_param_ids.py::test_discount[half_off] PASSED
test_param_ids.py::test_discount[free] PASSED

========================= 3 passed in 0.01s =========================
```

The output shows that pytest runs the same test function separately for each parameterized input. Each test case has a readable ID, making the results easier to understand.

## Expected Output

Tests pass successfully when the input data, expected results, and test conditions are correct. Expected failures marked with `xfail` are reported as expected rather than ordinary failures.