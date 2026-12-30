# Lab 04 – Fixtures and Test Data Management

This lab introduces pytest fixtures for managing test data and setup procedures. It covers reusable test setup, automatic cleanup, fixture scopes, shared fixtures, and factory fixtures.

## Topics Covered

- Creating and using reusable fixtures with `@pytest.fixture`
- Understanding the difference between setup and teardown
- Using `yield` for automatic resource cleanup
- Controlling fixture scope (function, class, module, and session)
- Sharing fixtures across test files using `conftest.py`
- Creating factory fixtures for customized test data
- Understanding test independence and reusable test data

## Files Included

- `bank.py` – Contains the BankAccount class with deposit and withdrawal methods.
- `conftest.py` – Defines shared fixtures for accounts and sample users.
- `test_before.py` – Demonstrates repetitive test setup without fixtures.
- `test_after.py` – Demonstrates reusable fixtures to simplify test setup.
- `test_teardown.py` – Demonstrates setup and cleanup using the yield pattern.
- `test_db_style.py` – Demonstrates database-style connection and disconnection using fixtures.
- `test_scope.py` – Demonstrates function and module fixture scopes.
- `test_session.py` – Demonstrates session-scoped fixtures.
- `test_shared_a.py` – Tests shared fixtures from conftest.py.
- `test_shared_b.py` – Demonstrates using shared fixtures across another test file.
- `test_factory.py` – Demonstrates basic factory fixtures.
- `test_factory_advanced.py` – Demonstrates advanced factory fixtures with custom data and cleanup.

## How to Run

Run all tests:

`pytest -v`

Run a specific test file:

`pytest test_after.py -v`

Show print statements, including setup and teardown messages:

`pytest test_teardown.py -v -s`

Observe fixture scope execution:

`pytest test_scope.py -v -s`

Run session-scoped fixtures:

`pytest test_session.py -v -s`

Run shared fixture tests together:

`pytest test_shared_a.py test_shared_b.py -v`

## Sample Output

When running `pytest test_after.py -v`, the terminal displays:

```text
test_after.py::test_deposit PASSED
test_after.py::test_withdraw PASSED

========================= 2 passed in 0.00s =========================
```

This indicates that both tests passed successfully using reusable fixtures.

## Expected Output

All tests pass successfully. Fixtures provide the required test data, execute setup and teardown procedures correctly, and maintain appropriate test isolation.