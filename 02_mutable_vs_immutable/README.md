# Mutable vs Immutable Objects in Python

This project demonstrates how Python handles **mutable** and **immutable** objects, how variable assignment works, and how shallow and deep copies differ.

The examples use integers and lists to show what happens when two variables refer to the same object, when a new object is assigned, and when objects are copied.

## Learning Objectives

By running this example, you will learn:

- The difference between mutable and immutable objects.
- How variable assignment creates another reference to an object rather than automatically copying it.
- Why changing an immutable value through reassignment does not change another variable.
- How modifying a shared mutable object affects all references to it.
- How `list.copy()` creates a shallow copy.
- How `copy.deepcopy()` creates an independent copy of nested objects.
- How mutable objects can be modified when passed to a function.

## Prerequisites

- Python 3.x
- No third-party packages are required.
- The `copy` module is included in Python's standard library.

Check your Python version:

```bash
python --version
```

Or:

```bash
python3 --version
```

## Project Structure

```text
mutable-vs-immutable/
└── main.py
```

Save the supplied Python code in a file named `main.py`.

## Run the Example

From the directory containing `main.py`:

```bash
python main.py
```

Or:

```bash
python3 main.py
```

## Examples Explained

### 1. Immutable Object – Integer

```python
a = 10
b = a

b = 20
```

Initially, `a` and `b` refer to the integer value `10`.

Assigning `20` to `b` makes `b` refer to the new integer value. It does not modify the integer object that `a` refers to.

**Expected output:**

```text
a = 10
b = 20
```

### 2. Mutable Object – List

```python
list_a = [1, 2, 3]
list_b = list_a

list_b.append(4)
```

Both variables refer to the same list.

Appending an item through `list_b` changes that shared list, so the change is visible through `list_a` too.

**Expected output:**

```text
list_a = [1, 2, 3, 4]
list_b = [1, 2, 3, 4]
```

### 3. Copying a List

```python
list_a = [1, 2, 3]
list_b = list_a.copy()

list_b.append(4)
```

`list.copy()` creates a new outer list.

Appending to `list_b` does not change `list_a`.

**Expected output:**

```text
list_a = [1, 2, 3]
list_b = [1, 2, 3, 4]
```

This is a **shallow copy**. Nested objects inside the list are still shared.

### 4. Passing a Mutable Object to a Function

```python
def add_product(cart):
    cart.append("Laptop")


my_cart = ["Mouse", "Keyboard"]
add_product(my_cart)
```

The function parameter `cart` refers to the same list object passed as `my_cart`.

Calling `append()` modifies that list, so the caller sees the change.

**Expected output:**

```text
Before function call: ['Mouse', 'Keyboard']
After function call: ['Mouse', 'Keyboard', 'Laptop']
```

### 5. Shallow Copy

```python
list_a = [[1, 2], [3, 4]]
list_b = list_a.copy()

list_b[0].append(99)
```

The outer lists are different objects, but their nested lists are shared.

The nested list at index `0` is therefore modified through both variables.

**Expected output:**

```text
list_a = [[1, 2, 99], [3, 4]]
list_b = [[1, 2, 99], [3, 4]]
```

### 6. Deep Copy

```python
import copy

list_a = [[1, 2], [3, 4]]
list_b = copy.deepcopy(list_a)

list_b[0].append(99)
```

`copy.deepcopy()` recursively copies the nested objects.

Modifying a nested list in `list_b` does not affect `list_a`.

**Expected output:**

```text
list_a = [[1, 2], [3, 4]]
list_b = [[1, 2, 99], [3, 4]]
```

## Expected Complete Output

```text
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
MUTABLE VS IMMUTABLE OBJECTS
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Example 1: Integer
a = 10
b = 20

Example 2: List
list_a = [1, 2, 3, 4]
list_b = [1, 2, 3, 4]

Example 3: Copy
list_a = [1, 2, 3]
list_b = [1, 2, 3, 4]

Example 4: Mutable object in function
Before function call: ['Mouse', 'Keyboard']
After function call: ['Mouse', 'Keyboard', 'Laptop']

Example 5: Shallow Copy
list_a = [[1, 2, 99], [3, 4]]
list_b = [[1, 2, 99], [3, 4]]

Example 6: Deep Copy
list_a = [[1, 2], [3, 4]]
list_b = [[1, 2, 99], [3, 4]]
```

## Quick Comparison

| Concept                        | What Happens?                                                                |
| ------------------------------ | ---------------------------------------------------------------------------- |
| Immutable object               | Its value cannot be changed in place.                                        |
| Mutable object                 | Its contents can be changed in place.                                        |
| Assignment (`b = a`)           | Both names refer to the same object; no copy is made.                        |
| Shallow copy (`a.copy()`)      | Creates a new outer collection but keeps references to nested objects.       |
| Deep copy (`copy.deepcopy(a)`) | Recursively copies nested objects, subject to the object's copying behavior. |
| Mutable function argument      | The function can mutate the same object referenced by the caller.            |

## Key Takeaways

Python variables are **names bound to objects**. Assignment does not automatically create a copy.

- With an immutable object such as an integer, an operation that appears to change its value creates or uses another value and rebinds the variable.
- With a mutable object such as a list, an in-place operation changes the object itself. Every name referring to that object observes the change.
- A shallow copy separates only the outer collection.
- A deep copy also copies nested objects, which is useful when independent nested data is required.

## Further Reading

- [Python Documentation – Data Model](https://docs.python.org/3/reference/datamodel.html)
- [Python Documentation – Copy Module](https://docs.python.org/3/library/copy.html)
