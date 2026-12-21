# Equality vs Identity in Python

This project demonstrates the difference between **equality (`==`)** and **identity (`is`)** in Python.

It explains how two variables can contain equal values but refer to different objects, and how Python's `id()` function helps inspect object identity.

## Learning Objectives

By running this example, you will learn:

- The difference between equality and identity.
- How the `==` operator compares values.
- How the `is` operator compares object identity.
- Why two lists with identical contents can still be different objects.
- How to use Python's built-in `id()` function to inspect object identity.

## Prerequisites

- Python 3.x
- No external libraries required.

Check your Python version:

```bash
python --version
```

## Project Structure

```text
equality-vs-identity/
└── main.py
```

Save the supplied Python code in a file named `main.py`.

## Run the Example

```bash
python main.py
```

## Examples Explained

### 1. Integer Comparison

```python
a = 100
b = 100

print(a == b)
print(a is b)
```

- `==` checks whether the values are equal.
- `is` checks whether both variables refer to the same object.

**Expected output in typical CPython implementations:**

```text
a == b : True
a is b : True
```

Python implementations may reuse certain immutable objects, such as small integers. However, this object reuse is an implementation detail and should not be relied upon.

### 2. List Comparison

```python
list_a = [1, 2, 3]
list_b = [1, 2, 3]

print(list_a == list_b)
print(list_a is list_b)
```

Both lists contain identical elements, but they are independently created objects.

- `==` returns `True` because their contents are equal.
- `is` returns `False` because they are different objects.

**Expected output:**

```text
list_a == list_b : True
list_a is list_b : False
```

### 3. Inspecting Object Identity Using `id()`

```python
list_a = [1, 2, 3]
list_b = [1, 2, 3]

print(id(list_a))
print(id(list_b))
```

The built-in `id()` function returns an integer representing an object's identity during its lifetime.

Since these lists are independently created objects, their IDs will be different while both objects exist.

**Example output:**

```text
list_a ID: 4378291200
list_b ID: 4378291264
```

Note: Actual ID values vary between executions and Python implementations.

## Expected Complete Output

```text
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
== VS IS: EQUALITY VS IDENTITY
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Example 1: Integer Comparison
a == b : True
a is b : True

Example 2: List Comparison
list_a == list_b : True
list_a is list_b : False

Example 3: Object Identity
list_a ID: <object_id_1>
list_b ID: <object_id_2>
```

The integer identity result shown above is typical of CPython for this example, but is not guaranteed by the Python language specification.

## Quick Comparison

| Operator / Function | Purpose                                                | Example  |
| ------------------- | ------------------------------------------------------ | -------- |
| `==`                | Compares values for equality                           | `a == b` |
| `is`                | Checks whether two references point to the same object | `a is b` |
| `id()`              | Returns an object's identity                           | `id(a)`  |

## Key Takeaways

- Use `==` when you want to compare values.
- Use `is` when you want to check whether two variables reference the exact same object.
- Two objects can be equal without being identical.
- Two variables can refer to the same object even if they have different names.
- Object IDs are unique among simultaneously existing objects, but their numerical values are not permanent identifiers.
- Avoid using `is` for ordinary value comparisons.

### Best Practice

Use `is` particularly when checking against `None`:

```python
if value is None:
    print("No value provided")
```

Prefer:

```python
a == b
```

for value comparisons rather than:

```python
a is b
```

## Further Reading

- [Python Documentation – Identity Comparisons](https://docs.python.org/3/reference/expressions.html#identity-comparisons)
- [Python Documentation – Built-in `id()` Function](https://docs.python.org/3/library/functions.html#id)
