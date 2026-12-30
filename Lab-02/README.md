# Lab 02 – Writing Effective Test Cases

This lab focuses on writing effective and reliable automated tests using Python and pytest. It covers test organization, test independence, boundary testing, descriptive test names, and positive and negative testing.

## Topics Covered

- Applying the Arrange, Act, Assert (AAA) pattern.
- Writing independent tests that can run in any order.
- Testing edge cases and boundary values.
- Using descriptive test names to document expected behavior.
- Writing positive tests for valid inputs and negative tests for invalid inputs.

## Files Included

- `bank.py` – Contains the BankAccount class with deposit and withdrawal methods.
- `grades.py` – Contains a function for converting numerical scores into letter grades.
- `validators.py` – Contains email and age validation functions.
- `test_bad_example.py` – Demonstrates a test that combines multiple actions.
- `test_bank.py` – Tests bank account deposit functionality using the AAA pattern.
- `test_dependent.py` – Demonstrates tests that depend on shared state.
- `test_grades.py` – Tests grade boundaries and invalid scores.
- `test_independent.py` – Demonstrates independent tests using fresh data.
- `test_named.py` – Demonstrates descriptive test names.
- `test_negative.py` – Tests invalid inputs and expected errors.
- `test_positive.py` – Tests valid inputs and accepted boundary values.

## How to Run

Run all tests:

`pytest -v`

Run a specific test file:

`pytest test_bank.py -v`

Run positive and negative tests together:

`pytest test_positive.py test_negative.py -v`

Run an individual test:

`pytest test_dependent.py::test_b_withdraw -v`

## Sample Output

When running `pytest test_positive.py test_negative.py -v`, the terminal displays test results:

```text
test_positive.py::test_valid_email_accepted PASSED
test_positive.py::test_valid_email_with_subdomain PASSED
test_positive.py::test_valid_age_accepted PASSED
test_positive.py::test_boundary_ages_accepted PASSED
test_negative.py::test_email_without_at_rejected PASSED
test_negative.py::test_email_without_domain_rejected PASSED
test_negative.py::test_negative_age_rejected PASSED
test_negative.py::test_age_as_string_rejected PASSED

========================= 8 passed in 0.01s =========================
```

## Expected Output

The tests verify that valid inputs are accepted, invalid inputs raise the expected exceptions, boundary values are handled correctly, and individual tests run independently without relying on shared state.