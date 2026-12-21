# Python Scope: LEGB Rule

This project demonstrates Python's **LEGB rule**, which defines the order in which Python searches for variable names.

LEGB stands for:

- **L – Local**
- **E – Enclosing**
- **G – Global**
- **B – Built-in**

Through five practical examples, this project explains variable scope, name resolution, and how the `global` keyword modifies a global variable.

## Learning Objectives

By running this example, you will learn:

- What variable scope means in Python.
- How Python resolves variable names using the LEGB rule.
- The difference between local, enclosing, global and built-in scopes.
- How inner functions access variables from enclosing functions.
- How to access and modify global variables using the `global` keyword.
- How Python uses built-in functions such as `sum()`, `len()`, `max()` and `min()`.

## Prerequisites

- Python 3.x
- No external libraries required.

Check your Python version:

```bash
python --version
```

## Project Structure

```text
python-legb-scope/
└── main.py
```

Save the supplied Python code in a file named `main.py`.

## Run the Example

```bash
python main.py
```

## Examples Explained

### 1. Local Scope

```python
name = "Global Developer"

def greet():
    name = "Local Developer"
    print(f"Inside function: {name}")

greet()

print(f"Outside function: {name}")
```

The variable `name` is defined both globally and locally.

Inside `greet()`, Python finds the local variable first and uses its value.

Outside the function, the global variable remains unchanged.

**Expected output:**

```text
Inside function: Local Developer
Outside function: Global Developer
```

**Key concept:** Local variables take precedence over global variables with the same name when accessed inside a function.

### 2. Enclosing Scope

```python
def outer_function():

    message = "Hello from Outer Function"

    def inner_function():
        print(message)

    inner_function()

outer_function()
```

Here, `inner_function()` is defined inside `outer_function()`.

The variable `message` belongs to the outer function, but the inner function can access it.

Python searches the enclosing scope when it cannot find a variable in the local scope.

**Expected output:**

```text
Hello from Outer Function
```

**Key concept:** Inner functions can access variables defined in their enclosing functions.

### 3. Global Scope

```python
company = "OpenAI"

def show_company():
    print(f"Company: {company}")

show_company()

print(f"Outside function: {company}")
```

The variable `company` is defined outside all functions, making it a global variable.

The function `show_company()` can access this variable without declaring it as `global` because it only reads its value.

**Expected output:**

```text
Company: OpenAI
Outside function: OpenAI
```

**Key concept:** Functions can read global variables without using the `global` keyword.

### 4. Using the `global` Keyword

```python
counter = 10

def update_counter():
    global counter
    counter = 20

print(f"Before function call: {counter}")

update_counter()

print(f"After function call: {counter}")
```

By default, assigning to a variable inside a function makes it local to that function.

The `global` keyword tells Python that `counter` refers to the variable defined at the module level.

As a result, the function updates the global variable.

**Expected output:**

```text
Before function call: 10
After function call: 20
```

**Key concept:** Use `global` when you need to reassign a global variable from inside a function.

### 5. Built-in Scope

```python
numbers = [10, 20, 30, 40, 50]

def calculate_total():
    print(f"Total: {sum(numbers)}")
    print(f"Count: {len(numbers)}")
    print(f"Maximum: {max(numbers)}")
    print(f"Minimum: {min(numbers)}")

calculate_total()
```

Python provides several built-in functions that are available without importing any external libraries.

This example uses:

| Function | Purpose                        | Result |
| -------- | ------------------------------ | -----: |
| `sum()`  | Calculates the sum of elements |    150 |
| `len()`  | Returns the number of elements |      5 |
| `max()`  | Returns the largest element    |     50 |
| `min()`  | Returns the smallest element   |     10 |

**Expected output:**

```text
Total: 150
Count: 5
Maximum: 50
Minimum: 10
```

**Key concept:** Built-in names are available throughout Python programs unless shadowed by another name.

## Understanding the LEGB Rule

When Python encounters a variable name inside a function, it searches for that name in the following order:

| Order | Scope     | Description                 | Example                                    |
| ----- | --------- | --------------------------- | ------------------------------------------ |
| 1     | Local     | Current function            | Variable defined inside `greet()`          |
| 2     | Enclosing | Outer or enclosing function | Variable defined inside `outer_function()` |
| 3     | Global    | Module-level scope          | Variable defined outside functions         |
| 4     | Built-in  | Python's built-in namespace | `sum()`, `len()`, `print()`                |

<details>
<summary>LEGB name resolution example</summary>

Consider the following code:

```python
name = "Global"

def outer():
    name = "Enclosing"

    def inner():
        name = "Local"
        print(name)

    inner()

outer()
```

Python finds `name` in the Local scope first.

Output:

```text
Local
```

If the local variable is removed, Python searches the Enclosing scope next.

</details>

## Expected Complete Output

```text
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
PYTHON SCOPE: LEGB RULE
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Example 1: Local Scope
Inside function: Local Developer
Outside function: Global Developer

Example 2: Enclosing Scope
Hello from Outer Function

Example 3: Enclosing Scope
Company: OpenAI
Outside function: OpenAI

Example 4: Using the global keyword
Before function call: 10
After function call: 20

Example 5: Built-in Scope
Total: 150
Count: 5
Maximum: 50
Minimum: 10
```

Note: The heading in Example 3 is printed as `Enclosing Scope` in the supplied code, although the example demonstrates Global Scope.

## Key Takeaways

- **Local:** Variables defined inside the current function.
- **Enclosing:** Variables defined in an outer function.
- **Global:** Variables defined at the module level.
- **Built-in:** Names provided by Python.
- Python follows the LEGB order when resolving variable names in functions.
- Reading a global variable does not require the `global` keyword.
- Reassigning a global variable inside a function requires the `global` keyword.
- The `nonlocal` keyword can be used to reassign variables in an enclosing function scope.

## Further Reading

- [Python Documentation – Naming and Binding](https://docs.python.org/3/reference/executionmodel.html#naming-and-binding)
- [Python Documentation – Scopes and Namespaces](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces)
- [Python Documentation – The `global` Statement](https://docs.python.org/3/reference/simple_stmts.html#the-global-statement)
- [Python Documentation – Built-in Functions](https://docs.python.org/3/library/functions.html)
