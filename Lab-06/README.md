# Lab 06 – Mocking and Test Doubles

This lab introduces mocking and test doubles in Python using `unittest.mock` and `pytest`. It demonstrates how to replace real dependencies with mock objects, control return values, simulate exceptions, patch methods, and verify function calls during testing.

## Topics Covered

- Creating mock objects using `unittest.mock.Mock`
- Controlling mock return values using `return_value`
- Simulating different results using `side_effect`
- Using `side_effect` with exceptions and functions
- Patching functions and external dependencies using `patch`
- Patching methods on classes using `patch.object`
- Verifying mock calls using `assert_called()` and `assert_called_once()`
- Mocking time-dependent functions
- Testing retry logic and simulated failures
- Understanding where to apply patches when importing dependencies

## Files Included

- `weather.py` – Contains weather-related functionality for testing.
- `test_problem.py` – Demonstrates the initial testing problem.
- `test_solution_preview.py` – Demonstrates a testing solution.
- `test_mock_basics.py` – Demonstrates basic mock objects.
- `payment.py` – Contains payment gateway and order processing examples.
- `test_payment.py` – Tests payment processing functionality.
- `payment_2.py` – Contains an additional payment gateway implementation.
- `test_patch_method.py` – Demonstrates patching a method on a class.
- `test_patch_method_2.py` – Tests an alternative payment implementation using `patch.object`.
- `return_value_example.py` – Contains an example of controlling return values.
- `test_return_value_example.py` – Tests the return value example.
- `test_return_values.py` – Demonstrates using multiple return values with `side_effect`.
- `notifications.py` – Contains notification-related functionality.
- `test_notifications.py` – Tests notification functionality using mocks.
- `date_utils.py` – Contains date and time utility functions.
- `test_date_utils.py` – Demonstrates patching date-dependent functionality.
- `test_weather_decorator.py` – Demonstrates patching using a decorator.
- `app.py` – Demonstrates importing a module before patching its dependency.
- `app2.py` – Demonstrates importing a function directly before patching.
- `test_verify_calls.py` – Demonstrates verifying mock function calls.
- `test_verify_payment.py` – Tests payment behavior and mock interactions.
- `test_mock_exceptions.py` – Demonstrates simulating exceptions using mocks.
- `retry.py` – Contains a retry mechanism for handling failed operations.
- `test_retry.py` – Tests retry behavior using mock side effects.
- `test_mock_time.py` – Demonstrates mocking the system time.
- `test_side_effect_func.py` – Demonstrates using a function as a mock side effect.

## How to Run

Run all tests:

`pytest -v`

Run a specific test file:

`pytest test_mock_basics.py -v`

Run tests for exception handling:

`pytest test_mock_exceptions.py -v`

Run retry tests:

`pytest test_retry.py -v`

Run time-mocking tests:

`pytest test_mock_time.py -v`

Run dynamic side-effect tests:

`pytest test_side_effect_func.py -v`

## Sample Output

Output when running `pytest test_mock_time.py -v`:

```text
test_mock_time.py::test_mocked_time PASSED 

============================== 1 passed in 0.04s ===============================
```

Output when running `pytest -v`:

```text
collected 25 items                                                                                                                                   

test_date_utils.py::test_report_name PASSED                                                                                                    [  4%]
test_mock_basics.py::test_mock_returns_configured_value PASSED                                                                                 [  8%]
test_mock_basics.py::test_mock_accepts_any_call PASSED                                                                                         [ 12%]
test_mock_basics.py::test_mock_attributes PASSED                                                                                               [ 16%]
test_mock_exceptions.py::test_handles_gateway_failure PASSED                                                                                   [ 20%]
test_mock_time.py::test_mocked_time PASSED                                                                                                     [ 24%]
test_notifications.py::test_notify_user_without_sending_email PASSED                                                                           [ 28%]
test_patch_method.py::test_patch_gateway_method PASSED                                                                                         [ 32%]
test_patch_method_2.py::test_patch_gateway_method PASSED                                                                                       [ 36%]
test_payment.py::test_order_processing PASSED                                                                                                  [ 40%]
test_problem.py::test_weather_description PASSED                                                                                               [ 44%]
test_retry.py::test_succeeds_after_retries PASSED                                                                                              [ 48%]
test_return_value_example.py::test_get_username PASSED                                                                                         [ 52%]
test_return_values.py::test_multiple_return_values PASSED                                                                                      [ 56%]
test_side_effect_func.py::test_dynamic_side_effect PASSED                                                                                      [ 60%]
test_solution_preview.py::test_hot_weather PASSED                                                                                              [ 64%]
test_solution_preview.py::test_freezing_weather PASSED                                                                                         [ 68%]
test_verify_calls.py::test_was_called PASSED                                                                                                   [ 72%]
test_verify_calls.py::test_was_called_once PASSED                                                                                              [ 76%]
test_verify_calls.py::test_called_with_arguments PASSED                                                                                        [ 80%]
test_verify_calls.py::test_call_count PASSED                                                                                                   [ 84%]
test_verify_payment.py::test_processor_charges_correct_amount PASSED                                                                           [ 88%]
test_verify_payment.py::test_processor_does_not_charge_on_invalid PASSED                                                                       [ 92%]
test_weather_decorator.py::test_pleasant_weather PASSED                                                                                        [ 96%]
test_weather_decorator.py::test_cold_weather PASSED                                                                                            [100%]

============================== 25 passed in 0.15s ===============================
```

## Expected Output

All tests pass successfully when the mock objects, return values, simulated exceptions, patched dependencies, and test conditions are configured correctly. Mocking allows tests to run without relying on real external services or dependencies.