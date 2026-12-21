# Python Decorators: Timer & Parameterized Retry

This project demonstrates Python decorators using two practical examples: a **Timer Decorator** and a **Parameterized Retry Decorator**.

It also demonstrates how multiple decorators can be applied to a single function and how decorator execution order works.

## Learning Objectives

By running this example, you will learn:

- What Python decorators are.
- How functions can be passed as arguments to other functions.
- How to create a basic decorator using an inner wrapper function.
- How `*args` and `**kwargs` help decorators support different function signatures.
- How to measure function execution time.
- How to create parameterized decorators.
- How to handle exceptions and retry failed operations.
- How to combine multiple decorators on a single function.
- How decorator application order affects function execution.

## Prerequisites

- Python 3.x
- Basic understanding of Python functions and exception handling.
- No external libraries required. The `time` module is part of Python's standard library.

## Project Structure

```text
python-decorators/
└── main.py
```

Save the supplied Python code in a file named `main.py`.

## Run the Example

```bash
python main.py
```

## Examples Explained

### 1. Timer Decorator

```python
import time

def timer(func):

    def wrapper(*args, **kwargs):

        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print(f"Execution time: {end - start:.2f} seconds")

        return result

    return wrapper
```

A decorator is a function that takes another function as an argument and extends or modifies its behavior without changing its original source code.

**How it works:**

1. `timer()` accepts a function as its argument.
2. It defines an inner function called `wrapper()`.
3. `wrapper()` records the start time.
4. It executes the original function.
5. It records the end time.
6. It calculates and prints the execution duration.
7. It returns the original function's result.

The `*args` and `**kwargs` parameters allow the wrapper to support functions with different positional and keyword arguments.

**Applying the decorator:**

```python
@timer
def process_data():
    time.sleep(2)
    print("Data processing completed")

process_data()
```

The `@timer` syntax is equivalent to:

```python
process_data = timer(process_data)
```

**Expected output:**

```text
Example 1: Timer Decorator
Data processing completed
Execution time: 2.00 seconds
```

The actual execution time may vary slightly.

### 2. Parameterized Retry Decorator

```python
def retry(max_attempts=3, delay=1):

    def decorator(func):

        def wrapper(*args, **kwargs):

            for attempt in range(1, max_attempts + 1):

                try:
                    print(f"\nAttempt {attempt}")
                    result = func(*args, **kwargs)
                    return result

                except Exception as error:
                    print(f"Attempt failed: {error}")
                    time.sleep(delay)

        return wrapper

    return decorator
```

Unlike a basic decorator, a parameterized decorator accepts configuration values.

In this example:

- `max_attempts` defines how many times the function should be attempted.
- `delay` defines the waiting time between attempts.
- `decorator()` accepts the original function.
- `wrapper()` executes the function and handles exceptions.

**Applying the decorator:**

```python
@retry(max_attempts=5, delay=2)
def process_payment():
    raise Exception("Payment service unavailable")

process_payment()
```

The payment function intentionally raises an exception to demonstrate retry behavior.

**Execution flow:**

1. Attempt 1: Payment fails.
2. Wait 2 seconds.
3. Attempt 2: Payment fails.
4. Wait 2 seconds.
5. Attempt 3: Payment fails.
6. Wait 2 seconds.
7. Attempt 4: Payment fails.
8. Wait 2 seconds.
9. Attempt 5: Payment fails.

The supplied implementation does not raise the final exception again or return an explicit failure value after all attempts are exhausted.

**Expected output:**

```text
Example 2: Retry Decorator

Attempt 1
Attempt failed: Payment service unavailable

Attempt 2
Attempt failed: Payment service unavailable

Attempt 3
Attempt failed: Payment service unavailable

Attempt 4
Attempt failed: Payment service unavailable

Attempt 5
Attempt failed: Payment service unavailable
```

### 3. Combining Multiple Decorators

The final example combines the timer and retry decorators.

```python
@timer
@retry(max_attempts=2, delay=1)
def process_payment():
    raise Exception("Payment service unavailable")

process_payment()
```

Multiple decorators can be applied to the same function.

Python applies decorators from the bottom upwards.

The above code is equivalent to:

```python
process_payment = timer(
    retry(max_attempts=2, delay=1)(process_payment)
)
```

**Execution flow:**

1. The timer decorator wraps the retry-decorated function.
2. The timer starts measuring execution time.
3. The retry decorator executes the payment function.
4. The payment function fails on the first attempt.
5. The retry decorator waits for one second.
6. The payment function fails on the second attempt.
7. The retry wrapper finishes without re-raising the exception.
8. The timer prints the total execution time.

**Expected output:**

```text
Example 3: Retry Decorator

Attempt 1
Attempt failed: Payment service unavailable

Attempt 2
Attempt failed: Payment service unavailable
Execution time: 1.00 seconds
```

The actual execution time may vary.

## Understanding Decorator Execution Order

Consider:

```python
@decorator_a
@decorator_b
def my_function():
    pass
```

Python interprets this as:

```python
my_function = decorator_a(decorator_b(my_function))
```

Therefore:

- `decorator_b` is applied first.
- `decorator_a` wraps the result.
- When the function is called, the outer decorator executes before the inner decorator.

In this project, the timer decorator measures the entire retry operation, including the delays between attempts.

## Quick Comparison

| Concept                 | Purpose                                                            |
| ----------------------- | ------------------------------------------------------------------ |
| Basic Decorator         | Extends function behavior without modifying the original function. |
| Wrapper Function        | Executes additional logic around the original function.            |
| `*args`                 | Accepts variable positional arguments.                             |
| `**kwargs`              | Accepts variable keyword arguments.                                |
| Parameterized Decorator | Accepts configuration values before decorating a function.         |
| Multiple Decorators     | Applies multiple layers of behavior to one function.               |

## Important Notes and Improvements

The supplied retry implementation is intended for learning decorator concepts. A few production considerations are worth noting:

1. **Re-raise the final exception:** The current implementation silently finishes after the last failed attempt.
2. **Avoid unnecessary final delays:** The current implementation sleeps even after the final failed attempt.
3. **Preserve function metadata:** Use `functools.wraps(func)` inside wrapper functions to preserve the original function's name and documentation.
4. **Use `time.perf_counter()`:** This is generally preferable to `time.time()` for measuring elapsed execution duration.
5. **Catch specific exceptions:** Production retry logic should normally catch only expected, recoverable exceptions.
6. **Consider retry policies:** Real-world systems may use exponential backoff, jitter and maximum delay limits.

## Key Takeaways

- Decorators allow additional behavior to be added to functions without changing their original implementation.
- A wrapper function is commonly used to execute logic before and after the original function.
- `*args` and `**kwargs` make decorators flexible.
- Parameterized decorators allow behavior to be configured.
- Multiple decorators are applied from bottom to top.
- A retry decorator can improve resilience when dealing with temporary failures.
- A timer decorator can help measure and monitor function execution time.

## Further Reading

- [Python Documentation – Decorators](https://docs.python.org/3/glossary.html#term-decorator)
- [Python Documentation – Function Definitions](https://docs.python.org/3/reference/compound_stmts.html#function-definitions)
- [Python Documentation – functools.wraps](https://docs.python.org/3/library/functools.html#functools.wraps)
- [Python Documentation – time Module](https://docs.python.org/3/library/time.html)
