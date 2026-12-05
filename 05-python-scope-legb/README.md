# Concept 4: Python Scope – LEGB Rule

## Overview

Scope determines where a variable can be accessed within a Python program.

Python follows the **LEGB rule** to resolve variable names. LEGB represents four levels of scope:

- **L – Local:** Variables defined inside the current function.
- **E – Enclosing:** Variables defined in the enclosing function.
- **G – Global:** Variables defined at the module level.
- **B – Built-in:** Names provided by Python's built-in namespace.

Understanding the LEGB rule helps developers manage variables, avoid naming conflicts, and write predictable Python code.

## Learning Objectives

- Understand the four levels of Python scope.
- Differentiate between local, enclosing, global, and built-in scope.
- Understand how Python resolves variable names.
- Learn how to modify global variables using the `global` keyword.
- Explore Python's built-in functions and namespace.

## Examples Covered

### Example 1: Local Scope

Demonstrates how local variables behave inside a function.

- Define a global variable named `name`.
- Create another variable with the same name inside a function.
- Print the variable from inside and outside the function.

**Key takeaway:** A local variable takes precedence over a global variable with the same name inside that function. The global variable remains unchanged.

### Example 2: Enclosing Scope

Demonstrates how an inner function accesses variables from its enclosing function.

- Define an outer function.
- Declare a variable inside the outer function.
- Access that variable from the inner function.

**Key takeaway:** Inner functions can access variables from their enclosing function scope.

### Example 3: Global Scope

Demonstrates how functions can access variables defined at the module level.

- Declare a global variable named `company`.
- Access it inside a function.
- Print it outside the function.

**Key takeaway:** Global variables can be read from inside functions without using the `global` keyword.

### Example 4: Using the `global` Keyword

Demonstrates how to modify a global variable from inside a function.

- Declare a global variable named `counter`.
- Use the `global` keyword inside a function.
- Update the global variable.
- Observe the value before and after the function call.

**Key takeaway:** The `global` keyword allows a function to reassign a variable in the module-level scope.

### Example 5: Built-in Scope

Demonstrates how Python's built-in functions are available without explicit imports.

- Create a list of numbers.
- Use `sum()` to calculate the total.
- Use `len()` to count elements.
- Use `max()` and `min()` to find the largest and smallest values.

**Key takeaway:** Python provides built-in functions that can be accessed directly from anywhere unless their names are shadowed by other variables.

## LEGB Rule – Quick Reference

| Scope     | Description                 | Example                             |
| --------- | --------------------------- | ----------------------------------- |
| Local     | Inside the current function | `name` inside `greet()`             |
| Enclosing | Inside an outer function    | `message` inside `outer_function()` |
| Global    | At the module level         | `company = "OpenAI"`                |
| Built-in  | Provided by Python          | `sum()`, `len()`, `max()`           |

**Variable lookup order:** Local → Enclosing → Global → Built-in.

## Running the Examples

No external dependencies or virtual environment are required.

Run the following command from the project directory:

```bash
python main.py
```

## References

- [Python Documentation – Execution Model](https://docs.python.org/3/reference/executionmodel.html)
- [Python Documentation – Global and Nonlocal Statements](https://docs.python.org/3/reference/simple_stmts.html#global)

---

**Understand scope. Master variable lookup. Write predictable Python code.**
