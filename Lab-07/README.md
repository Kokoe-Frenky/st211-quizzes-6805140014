# Lab 07 – Code Coverage and Quality Metrics

This lab introduces code coverage and branch coverage in Python using `pytest` and `pytest-cov`. It demonstrates how to measure test coverage, identify untested code, and improve test cases to achieve better coverage.

> **Note:** This is not a complete of Lab 07. The class stopped before finishing the whole lecture slides. Therefore, this repository includes the exercises and implementations covered during the class, rather than the complete lab from the lecture slides.

## Topics Covered

- Measuring code coverage using `pytest-cov`
- Generating terminal coverage reports
- Identifying missing lines in test coverage
- Generating HTML coverage reports
- Improving test cases to achieve 100% code coverage
- Understanding branch coverage
- Identifying uncovered branches
- Writing complete test cases to achieve 100% branch coverage

## Files Included

- `shipping.py` – Contains shipping cost calculation and free shipping eligibility functions.
- `test_shipping.py` – Demonstrates basic test cases for shipping calculations.
- `test_shipping_complete.py` – Contains additional test cases to achieve complete code coverage.
- `access.py` – Contains a function for checking user access based on role and account status.
- `test_access_weak.py` – Demonstrates basic tests and incomplete branch coverage.
- `test_access_complete.py` – Contains complete test cases to achieve 100% branch coverage.

## How to Run

**Run all tests:**

`pytest -v`

**Run shipping tests with code coverage:**

`pytest --cov=shipping test_shipping.py`

**Display missing lines in the coverage report:**

`pytest --cov=shipping --cov-report=term-missing test_shipping.py`

**Generate an HTML coverage report:**

`pytest --cov=shipping --cov-report=html test_shipping.py`

**Run complete shipping tests:**

`pytest --cov=shipping --cov-report=term-missing test_shipping_complete.py`

**Run basic access tests:**

`pytest --cov=access --cov-report=term-missing test_access_weak.py`

**Run access tests with branch coverage:**

`pytest --cov=access --cov-branch --cov-report=term-missing test_access_weak.py`

**Run complete access tests with branch coverage:**

`pytest --cov=access --cov-branch --cov-report=term-missing test_access_complete.py`

## Sample Output

Output when running the complete shipping tests `pytest --cov=shipping --cov-report=term-missing test_shipping_complete.py`:

```text
test_shipping_complete.py .....                                                                                                                [100%]

=================================================================== tests coverage ===================================================================
__________________________________________________ coverage: platform darwin, python 3.13.3-final-0 __________________________________________________

Name          Stmts   Miss  Cover   Missing
-------------------------------------------
shipping.py      11      0   100%
-------------------------------------------
TOTAL            11      0   100%
================================================================= 5 passed in 0.04s ==================================================================
```

Output when running the complete access tests with branch coverage `pytest --cov=access --cov-branch --cov-report=term-missing test_access_complete.py`:

```text
test_access_complete.py ....                                                                                                                   [100%]

=================================================================== tests coverage ===================================================================
__________________________________________________ coverage: platform darwin, python 3.13.3-final-0 __________________________________________________

Name        Stmts   Miss Branch BrPart  Cover   Missing
-------------------------------------------------------
access.py       5      0      2      0   100%
-------------------------------------------------------
TOTAL           5      0      2      0   100%
================================================================= 4 passed in 0.04s ==================================================================
```

## Expected Output

All test cases pass successfully. The complete shipping tests achieve 100% code coverage, while the complete access tests achieve 100% branch coverage.