# Python Argument Packing in Python

This project demonstrates **argument packing** in Python using `*args` and `**kwargs`.

It explains how Python functions can accept a variable number of positional and keyword arguments, making functions more flexible and reusable.

## Learning Objectives

By running this example, you will learn:

- How to define functions with fixed positional arguments.
- How `*args` collects multiple positional arguments.
- How `**kwargs` collects multiple keyword arguments.
- How to use positional and keyword arguments together.
- The difference between tuples and dictionaries used for argument packing.

## Prerequisites

- Python 3.x
- No external libraries required.

## Project Structure

```text
python-argument-packing/
└── main.py
```

Save the supplied Python code in a file named `main.py`.

## Run the Example

```bash
python main.py
```

## Examples Explained

### 1. Static Arguments

```python
def add(a, b):
    return a + b

print(add(10, 20))
```

This function accepts exactly two positional arguments: `a` and `b`.

It adds the two values and returns the result.

**Expected output:**

```text
Static Arguments
30
```

### 2. Positional Arguments – `*args`

```python
def add(*args):
    print(args)
    return sum(args)

print(add(10, 20))
print(add(10, 20, 30))
print(add(10, 20, 30, 40))
```

The `*args` syntax allows a function to accept any number of positional arguments.

Python collects these arguments into a **tuple**.

In this example:

- `add(10, 20)` collects `(10, 20)`.
- `add(10, 20, 30)` collects `(10, 20, 30)`.
- `add(10, 20, 30, 40)` collects `(10, 20, 30, 40)`.

The built-in `sum()` function calculates the total.

**Expected output:**

```text
Positional Arguments
(10, 20)
30
(10, 20, 30)
60
(10, 20, 30, 40)
100
```

### 3. Keyword Arguments – `**kwargs`

```python
def create_user(**kwargs):
    print(kwargs)

create_user(
    name="John",
    age=30,
    city="London"
)
```

The `**kwargs` syntax allows a function to accept any number of keyword arguments.

Python collects these arguments into a **dictionary**.

In this example:

- `name` is a dictionary key.
- `age` is a dictionary key.
- `city` is a dictionary key.

**Expected output:**

```text
Keyword Arguments
{'name': 'John', 'age': 30, 'city': 'London'}
```

You can access individual values using dictionary keys:

```python
def create_user(**kwargs):
    print(kwargs["name"])
    print(kwargs["age"])
    print(kwargs["city"])
```

### 4. Positional and Keyword Arguments Together

```python
def user_details(*args, **kwargs):

    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)


user_details(
    "John",
    30,
    city="London",
    profession="Developer"
)
```

A function can accept both positional and keyword arguments.

- `*args` collects positional arguments into a tuple.
- `**kwargs` collects keyword arguments into a dictionary.

In this example:

**Positional arguments:**

```python
("John", 30)
```

**Keyword arguments:**

```python
{
    "city": "London",
    "profession": "Developer"
}
```

**Expected output:**

```text
Positional & Keyword Arguments
Positional arguments: ('John', 30)
Keyword arguments: {'city': 'London', 'profession': 'Developer'}
```

## Understanding `*args` vs `**kwargs`

| Feature         | `*args`                               | `**kwargs`                         |
| --------------- | ------------------------------------- | ---------------------------------- |
| Purpose         | Accepts variable positional arguments | Accepts variable keyword arguments |
| Data type       | Tuple                                 | Dictionary                         |
| Argument format | `10, 20, 30`                          | `name="John", age=30`              |
| Access          | By index                              | By key                             |
| Example         | `args[0]`                             | `kwargs["name"]`                   |

## Argument Packing vs Unpacking

The same operators can also be used for unpacking arguments when calling functions.

**Packing:**

```python
def add(*args):
    return sum(args)

add(10, 20, 30)
```

Python packs the supplied positional arguments into a tuple.

**Unpacking:**

```python
def add(a, b, c):
    return a + b + c

numbers = [10, 20, 30]

print(add(*numbers))
```

The `*` operator unpacks the list into individual positional arguments.

Similarly, `**` can unpack a dictionary into keyword arguments:

```python
def create_user(name, age):
    print(name, age)

user = {
    "name": "John",
    "age": 30
}

create_user(**user)
```

## Key Takeaways

- `*args` allows functions to accept a variable number of positional arguments.
- `**kwargs` allows functions to accept a variable number of keyword arguments.
- `args` is stored as a tuple.
- `kwargs` is stored as a dictionary.
- Both can be used together in the same function.
- The names `args` and `kwargs` are conventions; the `*` and `**` operators provide the actual functionality.
- Argument packing makes functions flexible and reusable.

## Further Reading

- [Python Documentation – Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python Documentation – Unpacking Argument Lists](https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists)
- [Python Documentation – Function Definitions](https://docs.python.org/3/reference/compound_stmts.html#function-definitions)
