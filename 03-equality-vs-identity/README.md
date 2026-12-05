# Concept 2: Equality vs Identity

## Overview

Python provides two operators for comparison: `==` and `is`.

Although they may sometimes return the same result, they serve different purposes.

- `==` checks whether two objects have equal values.
- `is` checks whether two references point to the same object in memory.

Understanding the difference is important for writing reliable Python code and avoiding unexpected comparison behaviour.

## Learning Objectives

- Understand the difference between equality and identity.
- Learn how `==` compares object values.
- Learn how `is` checks object identity.
- Inspect object identity using Python's `id()` function.
- Understand why equal objects are not necessarily identical.

## Examples Covered

### Example 1: Integer Comparison

Demonstrates equality and identity comparisons using integer objects.

- Create two integer variables with the same value.
- Compare them using `==`.
- Compare them using `is`.

**Key takeaway:** Equal integer values may also refer to the same object because Python can reuse certain integer objects. This behaviour should not be relied upon.

### Example 2: List Comparison

Demonstrates the difference between equality and identity using lists.

- Create two separate lists with identical elements.
- Compare them using `==`.
- Compare them using `is`.

**Key takeaway:** Two separate objects can contain identical values without being the same object.

### Example 3: Inspecting Object Identity Using `id()`

Demonstrates how Python's built-in `id()` function identifies objects.

- Create two separate lists.
- Retrieve their identities using `id()`.
- Compare the returned identity values.

**Key takeaway:** During an object's lifetime, its identity remains constant. In CPython, `id()` commonly represents a memory-address-like value.

## Important Comparison

| Operator / Function | Purpose                      |
| ------------------- | ---------------------------- |
| `==`                | Checks value equality        |
| `is`                | Checks object identity       |
| `id()`              | Returns an object's identity |

## Best Practices

- Use `==` when comparing values such as strings, numbers, lists, and other data.
- Use `is` when checking whether two references point to the same object.
- Do not use `is` to compare strings or numbers.
- Use `is None` when checking whether a variable contains `None`.

## Running the Examples

No external dependencies or virtual environment are required.

Run the following command from the project directory:

```bash
python main.py
```

## References

- [Python Documentation – Comparisons](https://docs.python.org/3/reference/expressions.html#comparisons)
- [Python Documentation – Built-in Functions (`id`)](https://docs.python.org/3/library/functions.html#id)

---

**Compare values with `==`. Check identity with `is`.**
