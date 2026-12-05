# Python for Developers

A practical, hands-on Python learning series designed for developers who want to strengthen their Python fundamentals, understand modern development workflows, and build production-ready applications.

This repository contains independent learning modules covering Python concepts, tools, techniques, and development practices through practical examples and experiments.

## 📚 Projects

### 01. Python Virtual Environments: `venv` vs `uv`

Explore traditional and modern approaches to managing Python environments and dependencies.

Topics include:

- Python virtual environments using `venv`.
- Dependency management using `pip`.
- Astral's `uv` package manager.
- `pyproject.toml` and `uv.lock`.
- Environment creation and dependency installation benchmarks.

📖 [Read Project 01 – Detailed Guide](01-python-venv-vs-uv/README.md)

---

### 02. Mutable vs Immutable Objects

Understand how Python objects behave when modified, copied, or passed between functions.

Topics include:

- Mutable and immutable objects.
- Object references and assignments.
- Shallow copy vs deep copy.
- Mutable objects passed to functions.

📖 [Read Project 02 – Detailed Guide](02-mutable-vs-immutable/README.md)

---

### 03. Equality vs Identity

Understand the difference between comparing object values and checking object identity.

Topics include:

- Equality operator (`==`).
- Identity operator (`is`).
- Object identity using `id()`.
- Comparing integers and lists.

📖 [Read Project 03 – Detailed Guide](03-equality-vs-identity/README.md)

---

### 04. Python Nested Functions

Explore how functions can be defined inside other functions and access enclosing variables.

Topics include:

- Nested functions.
- Inner and outer functions.
- Accessing enclosing variables.
- Organizing related functionality.

📖 [Read Project 04 – Detailed Guide](04-nested-functions/README.md)

---

### 05. Python Scope – LEGB Rule

Understand how Python resolves variable names using its scope resolution mechanism.

Topics include:

- Local scope.
- Enclosing scope.
- Global scope.
- Built-in scope.
- The `global` keyword.
- LEGB lookup order.

📖 [Read Project 05 – Detailed Guide](05-python-scope-legb/README.md)

---

### 06. Python Argument Packing

Learn how to write flexible functions that accept variable numbers of arguments.

Topics include:

- Static positional arguments.
- Variable positional arguments (`*args`).
- Variable keyword arguments (`**kwargs`).
- Combining positional and keyword arguments.

📖 [Read Project 06 – Detailed Guide](06-argument-packing/README.md)

---

### 07. Python Decorators

Understand how Python decorators work, from built-in decorators to creating custom and parameterized decorators.

**Concepts Covered:**

- Built-in decorators (`@staticmethod`)
- Creating custom decorators
- Wrapper functions
- Passing `*args` and `**kwargs` to decorators
- Parameterized decorators
- Retry decorator with configurable attempts and delay
- Combining multiple decorators
- Decorator execution order

[Explore Project 07](07-python-decorators/README.md)

---

### 08. Threading vs Multiprocessing

Understand Python concurrency by comparing sequential execution, threading, and multiprocessing for I/O-bound and CPU-bound workloads.

**Concepts Covered:**

- Sequential execution
- Python threading
- ThreadPoolExecutor
- Python multiprocessing
- ProcessPoolExecutor
- I/O-bound vs CPU-bound workloads
- Performance comparison across execution approaches
- Understanding the impact of the GIL

[Explore Project 08](08-threading-vs-multiprocessing/README.md)

---

## 🛠️ Prerequisites

- Basic programming knowledge.
- Python 3 installed.
- A code editor such as VS Code or PyCharm.
- Terminal or command-line access.

Some projects may require additional tools or dependencies. Refer to the individual project README files for requirements and setup instructions.

## 🎯 Learning Philosophy

This repository follows a practical, developer-oriented learning approach:

1. **Learn by doing:** Every topic includes hands-on examples.
2. **Understand the fundamentals:** Focus on how Python works, not just syntax.
3. **Experiment:** Modify the examples and observe the results.
4. **Think like a developer:** Connect Python concepts to real-world software development.
5. **Build progressively:** Move from fundamentals towards advanced development practices.

## 🚀 What's Next?

This repository will continue to grow with additional projects covering:

- Advanced Python concepts.
- Object-oriented programming.
- Iterators, generators, and decorators.
- Python concurrency and asynchronous programming.
- API development using FastAPI.
- Testing and code quality.
- Production-ready Python development.

---

**Learn Python. Understand the concepts. Build like a developer.**
