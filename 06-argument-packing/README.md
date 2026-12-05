# Concept 5: Argument Packing – `*args` and `**kwargs`

## Overview

Python allows functions to accept a variable number of arguments using argument packing.

Two special syntaxes are used:

- `*args` collects additional positional arguments into a tuple.
- `**kwargs` collects additional keyword arguments into a dictionary.

This makes functions more flexible because they can accept different numbers of arguments without requiring a fixed parameter list.

## Learning Objectives

- Understand fixed positional arguments.
- Learn how to use `*args` for variable positional arguments.
- Learn how to use `**kwargs` for variable keyword arguments.
- Understand how to combine positional and keyword arguments.
- Explore practical use cases for flexible function definitions.

## Examples Covered

### Example 1: Static Arguments

Demonstrates a function that accepts a fixed number of positional arguments.

- Define a function with two parameters.
- Pass two values when calling the function.
- Return their sum.

**Key takeaway:** Without argument packing, the function expects the specified number of arguments.

### Example 2: Positional Arguments – `*args`

Demonstrates how `*args` handles a variable number of positional arguments.

- Define a function using `*args`.
- Pass different numbers of positional arguments.
- Observe how Python collects them into a tuple.
- Use `sum()` to calculate their total.

**Key takeaway:** `*args` allows a function to accept any number of positional arguments. The collected values are available as a tuple.

### Example 3: Keyword Arguments – `**kwargs`

Demonstrates how `**kwargs` handles a variable number of keyword arguments.

- Define a function using `**kwargs`.
- Pass multiple named arguments.
- Observe how Python collects them into a dictionary.

**Key takeaway:** `**kwargs` allows a function to accept any number of keyword arguments. The collected values are available as a dictionary.

### Example 4: Positional and Keyword Arguments Together

Demonstrates how a function can accept both types of variable arguments.

- Use `*args` to collect positional arguments.
- Use `**kwargs` to collect keyword arguments.
- Pass both types when calling the function.
- Observe how each group is stored separately.

**Key takeaway:** `*args` and `**kwargs` can be combined to build flexible functions that accept both positional and keyword arguments.

## Quick Reference

| Syntax     | Purpose                                | Data Type  |
| ---------- | -------------------------------------- | ---------- |
| `*args`    | Collects variable positional arguments | Tuple      |
| `**kwargs` | Collects variable keyword arguments    | Dictionary |

## Running the Examples

No external dependencies or virtual environment are required.

Run the following command from the project directory:

```bash
python main.py
```

## References

- [Python Documentation – Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python Documentation – Function Definitions](https://docs.python.org/3/reference/compound_stmts.html#function-definitions)

---

**Write flexible functions. Handle variable inputs. Build reusable Python code.**
