# Concept 3: Python Nested Functions

## Overview

A nested function is a function defined inside another function.

Python allows inner functions to access variables from their enclosing functions. This is useful for organizing code, encapsulating logic, and creating reusable functionality within a specific scope.

This hands-on example demonstrates how nested functions work through a practical tax calculation scenario.

## Learning Objectives

- Understand what nested functions are.
- Learn how to define a function inside another function.
- Understand how an inner function accesses variables from its outer function.
- Explore how nested functions help organize related logic.
- Apply nested functions to a practical calculation.

## Examples Covered

### Example 1: Basic Nested Function

Demonstrates a nested function through a practical price and tax calculation.

- Define an outer function named `calculate_total()`.
- Declare the tax percentage inside the outer function.
- Define an inner function named `calculate_tax()`.
- Access the outer function's `price` and `tax` variables from the inner function.
- Calculate the final price including tax.

**Key takeaway:** An inner function can access variables from its enclosing function without passing them as additional arguments.

## Code Walkthrough

The example follows this execution flow:

1. `calculate_total(1000)` is called.
2. The tax percentage is set to 18%.
3. The inner function `calculate_tax()` calculates the tax amount.
4. The outer function adds the tax to the original price.
5. The final amount is returned.

**Expected output:**

```text
Original Price: 1000
Tax Percentage: 18%
Total Price: 1180.0
```

## Running the Example

No external dependencies or virtual environment are required.

Run the following command from the project directory:

```bash
python main.py
```

## References

- [Python Documentation – Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python Documentation – Execution Model and Scope](https://docs.python.org/3/reference/executionmodel.html)

---

**Organize related logic. Understand function scope. Write cleaner Python code.**
