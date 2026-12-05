# Concept 1: Mutable vs Immutable Objects

## Overview

In Python, every variable refers to an object. Objects can be classified as **mutable** or **immutable**, depending on whether their state can be changed after creation.

Understanding mutability is important because it affects variable assignments, object references, function arguments, and copying behaviour.

This hands-on example demonstrates how mutable and immutable objects behave in Python.

## Learning Objectives

- Understand mutable and immutable objects.
- Understand how variables reference objects.
- Learn how modifying mutable objects affects shared references.
- Understand how to copy objects.
- Differentiate between shallow copy and deep copy.
- Understand how mutable objects behave when passed to functions.

## Examples Covered

### Example 1: Immutable Objects – Integer

Demonstrates how integers behave as immutable objects.

- Assign one variable to another.
- Reassign the second variable.
- Observe that the original variable remains unchanged.

**Key takeaway:** Reassigning a variable does not modify the original integer object.

### Example 2: Mutable Objects – List

Demonstrates how two variables can reference the same list object.

- Assign one list variable to another.
- Modify the list using `append()`.
- Observe how the change is reflected through both variables.

**Key takeaway:** Both variables reference the same mutable object, so changes are visible through either reference.

### Example 3: Copy

Demonstrates how to create a separate list using the `copy()` method.

- Create a list.
- Copy it into another variable.
- Modify the copied list.
- Observe that the original list remains unchanged.

**Key takeaway:** A separate copy prevents modifications to the outer list from affecting the original.

### Example 4: Mutable Objects Passed to Functions

Demonstrates how mutable objects behave when passed as function arguments.

- Pass a list to a function.
- Modify the list inside the function.
- Observe the change in the original list.

**Key takeaway:** Functions receive references to objects. Mutating a passed list affects the original object.

### Example 5: Shallow Copy

Demonstrates how shallow copying works with nested lists.

- Create a nested list.
- Create a shallow copy using `copy()`.
- Modify an inner list.
- Observe how the modification affects both lists.

**Key takeaway:** A shallow copy creates a new outer object, but nested mutable objects remain shared.

### Example 6: Deep Copy

Demonstrates how to create independent copies of nested objects using Python's `copy` module.

- Create a nested list.
- Use `copy.deepcopy()` to create an independent copy.
- Modify an inner list.
- Observe that the original remains unchanged.

**Key takeaway:** Deep copying recursively copies nested objects, avoiding shared references within the copied structure.

## Running the Examples

No external dependencies or virtual environment are required. The example uses Python's standard library.

Run the following command from the project directory:

```bash
python main.py
```

## Important Takeaways

| Concept             | Behaviour                                    |
| ------------------- | -------------------------------------------- |
| Immutable object    | Cannot be modified after creation            |
| Mutable object      | Can be modified after creation               |
| Variable assignment | Creates another reference to the same object |
| `list.copy()`       | Creates a shallow copy                       |
| `copy.deepcopy()`   | Creates an independent deep copy             |
| Function arguments  | Pass object references to functions          |

## References

- [Python Documentation – Data Model](https://docs.python.org/3/reference/datamodel.html)
- [Python Documentation – Copy Module](https://docs.python.org/3/library/copy.html)

---

**Understand object behaviour. Avoid unintended side effects. Write better Python code.**
