# Python Decorators

Learn how Python decorators work by building practical examples using built-in and custom decorators.

## Concepts Covered

### 1. Timer Decorator

Create a custom `@timer` decorator to measure function execution time.

**What it demonstrates:**

- Creating a custom decorator.
- Wrapping a function using an inner function.
- Supporting positional and keyword arguments with `*args` and `**kwargs`.
- Measuring execution time using Python's `time` module.
- Returning the original function's result.

**Example:**

```python
@timer
def process_data():
    time.sleep(2)
    print("Data processing completed")
```

### 2. Parameterized Retry Decorator

Build a custom `@retry` decorator that retries a function when it raises an exception.

**What it demonstrates:**

- Creating parameterized decorators.
- Understanding the three-level nested function structure:
  - `retry()` – accepts decorator configuration.
  - `decorator(func)` – receives the function.
  - `wrapper()` – executes the retry logic.
- Configuring maximum attempts and delay.
- Handling exceptions during function execution.

**Example:**

```python
@retry(max_attempts=5, delay=2)
def process_payment():
    raise Exception("Payment service unavailable")
```

### 3. Combining Multiple Decorators

Apply multiple decorators to the same function.

**What it demonstrates:**

- Stacking multiple decorators.
- Understanding decorator execution order.
- Combining timing and retry functionality.

**Example:**

```python
@timer
@retry(max_attempts=2, delay=1)
def process_payment():
    raise Exception("Payment service unavailable")
```

The retry decorator executes the function, while the timer decorator measures the overall execution time, including retries and delays.

## Project Structure

```text
07-python-decorators/
├── main.py
└── README.md
```

## How to Run

No external dependencies are required. This project uses Python's built-in `time` module.

```bash
python main.py
```

## Key Takeaways

- Decorators modify or extend function behaviour without changing the original function's code.
- `wrapper()` allows us to execute additional logic before or after a function call.
- `*args` and `**kwargs` make decorators reusable with different function signatures.
- Parameterized decorators allow behaviour to be configured.
- Multiple decorators can be stacked to combine functionality.

**Learn Python. Understand the concepts. Build like a developer.**
