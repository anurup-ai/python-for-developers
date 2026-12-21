# Python Nested Functions

This project demonstrates **nested functions** in Python, where a function is defined inside another function.

It explains how an inner function can access variables from its enclosing function and how nested functions help organize reusable logic within a specific scope.

## Learning Objectives

By running this example, you will learn:

- What nested functions are.
- How to define a function inside another function.
- How an inner function accesses variables from its enclosing function.
- How Python handles enclosing function scope.
- How nested functions help encapsulate logic.

## Prerequisites

- Python 3.x
- No external libraries required.

Check your Python version:

```bash
python --version
```

## Project Structure

```text
python-nested-functions/
└── main.py
```

Save the supplied Python code in a file named `main.py`.

## Run the Example

```bash
python main.py
```

## Example Explained

### 1. Basic Nested Function

```python
def calculate_total(price):

    tax = 18

    def calculate_tax():
        return price * tax / 100

    total = price + calculate_tax()

    return total


result = calculate_total(1000)
```

**How it works:**

1. `calculate_total()` is the outer function.
2. It accepts `price` as an argument.
3. The variable `tax` is defined inside the outer function.
4. `calculate_tax()` is the inner function.
5. The inner function accesses `price` and `tax` from the enclosing function's scope.
6. It calculates the tax amount and returns it.
7. The outer function adds the tax to the original price and returns the total.

For an original price of 1000 and an 18% tax rate:

- Original Price = 1000
- Tax = 180
- Total Price = 1180

**Expected output:**

```text
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
PYTHON NESTED FUNCTIONS
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Example 1: Basic Nested Function
Original Price: 1000
Tax Percentage: 18%
Total Price: 1180.0
```

## Understanding Nested Function Scope

Python follows the LEGB rule when resolving variable names:

| Scope     | Description                                              |
| --------- | -------------------------------------------------------- |
| Local     | Variables defined inside the current function.           |
| Enclosing | Variables defined in the outer or enclosing function.    |
| Global    | Variables defined at the module level.                   |
| Built-in  | Names provided by Python, such as `print()` and `len()`. |

In this example, `calculate_tax()` accesses `price` and `tax` from the **Enclosing** scope.

The inner function can read these variables without declaring them as `global` or `nonlocal`.

## Key Takeaways

- A nested function is a function defined inside another function.
- Inner functions can access variables from their enclosing function.
- Variables defined inside the outer function are not directly accessible outside it.
- Nested functions help encapsulate logic that is relevant only to the outer function.
- Nested functions are useful building blocks for closures, decorators and function factories.

## Further Reading

- [Python Documentation – Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python Documentation – Scopes and Namespaces](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces)
