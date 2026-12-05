# 5 Python Concepts Every Developer Should Know

A hands-on Python learning repository covering five foundational
concepts that help developers understand how Python handles objects,
comparisons, functions, scope, and function arguments.

## Concepts Covered

- Mutable vs Immutable
- Equality vs Identity
- Nested Functions
- Python Scope -- LEGB
- Argument Packing

Each concept is demonstrated through small, executable Python examples.

## Repository Structure

```text
02-5-python-concepts-every-developer-should-know/
├── 01-mutable-vs-immutable/
│   └── main.py
├── 02-equality-vs-identity/
│   └── main.py
├── 03-nested-functions/
│   └── main.py
├── 04-python-scope-legb/
│   └── main.py
├── 05-argument-packing/
│   └── main.py
├── .gitignore
└── README.md
```

## 1. Mutable vs Immutable Objects

Understand how Python objects behave when assigned, modified, or copied.

Topics demonstrated: - Integer assignment - List objects - Copying lists

Run the example:

```bash
python 01-mutable-vs-immutable/main.py
```

## 2. Equality vs Identity

Understand the difference between comparing values and checking whether
two variables refer to the same object.

Key operators: - `==` checks value equality. - `is` checks object
identity.

Topics demonstrated: - Integer comparison - List comparison - Object
identity using `id()`

Run the example:

```bash
python 02-equality-vs-identity/main.py
```

## 3. Nested Functions

Learn how a function can be defined and called inside another function.

Topics demonstrated: - Outer and inner functions - Calling an inner
function from its outer function - Accessing variables from the
enclosing function scope

The example calculates a total by using an inner function to calculate
tax.

Run the example:

```bash
python 03-nested-functions/main.py
```

## 4. Python Scope -- LEGB Rule

Understand how Python looks up variable names.

LEGB stands for:

1.  **Local** -- Names defined inside the current function.
2.  **Enclosing** -- Names in the scope of enclosing functions.
3.  **Global** -- Names defined at the module level.
4.  **Built-in** -- Names provided by Python, such as `print()`,
    `sum()`, and `max()`.

Topics demonstrated: - Local scope - Enclosing scope - Global scope -
The `global` keyword - Built-in scope

Run the example:

```bash
python 04-python-scope-legb/main.py
```

## 5. Argument Packing -- `*args` and `**kwargs`

Learn how to write functions that accept a variable number of arguments.

- `*args` collects extra positional arguments into a tuple.
- `**kwargs` collects extra keyword arguments into a dictionary.
- `*` and `**` can also unpack an iterable or dictionary when calling
  a function.

Topics demonstrated: - Fixed or static arguments - Variable positional
arguments - Variable keyword arguments - Combining positional and
keyword arguments

Run the example:

```bash
python 05-argument-packing/main.py
```

## Running the Examples

### Prerequisites

- Python 3.10 or later recommended
- A terminal (macOS, Linux, or Windows)

No third-party Python packages are required for the examples in this
repository.

### Run an individual concept

From the repository root, run the relevant command shown in each
section. For example:

```bash
python 05-argument-packing/main.py
```

On systems where the Python 3 command is named `python3`, use:

```bash
python3 05-argument-packing/main.py
```

## Learning Approach

The repository is organized as a sequence of short, focused examples:

1.  Read the concept.
2.  Inspect the code in that concept's `main.py`.
3.  Run it from the repository root.
4.  Observe the output.
5.  Modify the values or code and run it again to explore the behaviour.

## Contributing

Suggestions, corrections, and additional examples are welcome. Keep
examples focused, easy to run, and accompanied by clear output.

---

**Purpose:** Build a stronger understanding of Python fundamentals
through practical, runnable code.
