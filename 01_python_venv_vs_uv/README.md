# Python Virtual Environments: venv vs uv

This project demonstrates two approaches to Python virtual environment and dependency management: **Python's built-in `venv` with `pip` and Astral's `uv`**.

It provides equivalent Python applications using both approaches, allowing you to compare environment creation, dependency installation, project configuration and reproducibility.

## Learning Objectives

- Understand Python virtual environments.
- Create isolated environments using `venv`.
- Install dependencies using `pip`.
- Understand modern Python project management using `uv`.
- Explore `pyproject.toml` and `uv.lock`.
- Compare dependency management workflows.
- Execute identical applications in different environments.
- Understand how to benchmark environment setup.

## Prerequisites

- Python 3.13 or later.
- Terminal (macOS/Linux) or PowerShell (Windows).
- `pip` for the venv implementation.
- `uv` for the uv implementation.

Check Python:

```bash
python --version
```

Check uv:

```bash
uv --version
```

Install uv using the [official installation guide](https://docs.astral.sh/uv/getting-started/installation/).

## Project Structure

```text
01_python_venv_vs_uv/
│
├── venv_demo/
│   ├── main.py
│   └── requirements.txt
│
├── uv_demo/
│   ├── main.py
│   ├── pyproject.toml
│   └── uv.lock
│
├── benchmarks/
│   ├── benchmark_venv.sh
│   ├── benchmark_uv.sh
│   ├── benchmark_venv.ps1
│   └── benchmark_uv.ps1
│
├── .gitignore
└── README.md
```

## Dependencies

Both implementations use the same direct dependencies:

| Package    | Version | Purpose             |
| ---------- | ------- | ------------------- |
| FastAPI    | 0.115.6 | Web framework       |
| Pydantic   | 2.10.4  | Data validation     |
| SQLAlchemy | 2.0.36  | SQL toolkit and ORM |

### venv Dependencies

Dependencies are declared in `venv_demo/requirements.txt`.

```text
fastapi==0.115.6
pydantic==2.10.4
sqlalchemy==2.0.36
```

### uv Dependencies

Dependencies are declared in `uv_demo/pyproject.toml`, while `uv.lock` records the resolved dependency versions.

```toml
[project]
name = "uv-demo"
version = "0.1.0"
requires-python = ">=3.13"
dependencies = [
    "fastapi==0.115.6",
    "pydantic==2.10.4",
    "sqlalchemy==2.0.36",
]
```

## Implementation 1: Python venv + pip

Python's built-in `venv` module creates an isolated Python environment. Dependencies are installed using `pip`.

### macOS / Linux

Navigate to the venv project:

```bash
cd venv_demo
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

Deactivate the environment:

```bash
deactivate
```

### Windows PowerShell

```powershell
cd venv_demo

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip

pip install -r requirements.txt

python main.py
```

To deactivate:

```powershell
deactivate
```

## Implementation 2: uv

`uv` is a fast Python package and project manager that provides integrated environment and dependency management.

The project uses:

- `pyproject.toml` for project metadata and dependency declarations.
- `uv.lock` for reproducible dependency resolution.
- `.venv` for the project virtual environment.

### macOS / Linux

Navigate to the uv project:

```bash
cd uv_demo
```

Synchronize the environment:

```bash
uv sync
```

Run the application:

```bash
uv run python main.py
```

Alternatively, activate the environment manually:

```bash
source .venv/bin/activate

python main.py
```

### Windows PowerShell

```powershell
cd uv_demo

uv sync

uv run python main.py
```

Alternatively:

```powershell
.\.venv\Scripts\Activate.ps1

python main.py
```

## Understanding the Application

Both `main.py` files contain identical application logic.

The application displays:

- Python version.
- Operating system and platform information.
- FastAPI version.
- Pydantic version.
- SQLAlchemy version.

Example output:

```text
=============================================
PYTHON ENVIRONMENT COMPARISON
=============================================
Python Version : 3.13.x
Platform       : <platform information>
---------------------------------------------
FastAPI        : 0.115.6
Pydantic       : 2.10.4
SQLAlchemy     : 2.0.36
---------------------------------------------
Application executed successfully!
```

The Python version and platform information depend on the machine and environment.

## Benchmarking

The project includes benchmark scripts for both environment management approaches.

Available scripts:

| Platform      | venv                 | uv                 |
| ------------- | -------------------- | ------------------ |
| macOS / Linux | `benchmark_venv.sh`  | `benchmark_uv.sh`  |
| Windows       | `benchmark_venv.ps1` | `benchmark_uv.ps1` |

### Benchmark Execution

The supplied benchmark scripts are designed to remove the existing virtual environment, recreate it and install dependencies.

However, the current scripts use directory names with hyphens (`venv-demo` and `uv-demo`), whereas the actual project directories use underscores (`venv_demo` and `uv_demo`).

Update those `cd` / `Set-Location` commands before executing the scripts.

You can also perform the setup manually using the commands documented above.

### Benchmark Methodology

For a fair comparison:

1. Use the same machine.
2. Use the same Python version.
3. Use equivalent dependency versions.
4. Compare cold-cache runs separately from warm-cache runs.
5. Execute each approach multiple times.
6. Record environment creation and dependency installation time separately.

**Note:** The supplied benchmark scripts do not currently calculate or print elapsed time. Use an external timer or add timing logic before collecting benchmark results.

## venv + pip vs uv

| Feature                | venv + pip                | uv                          |
| ---------------------- | ------------------------- | --------------------------- |
| Environment creation   | `python -m venv`          | `uv sync`                   |
| Package installation   | `pip install`             | `uv sync`                   |
| Dependency declaration | `requirements.txt`        | `pyproject.toml`            |
| Lock file              | Not included in this demo | `uv.lock`                   |
| Environment execution  | Activate and run Python   | `uv run`                    |
| Dependency resolution  | pip                       | uv                          |
| Workflow               | Separate tools            | Integrated project workflow |

## Key Takeaways

- `venv` is Python's built-in solution for creating isolated environments.
- `pip` manages Python package installation.
- `uv` integrates environment and dependency management into one workflow.
- `requirements.txt` is a straightforward way to define dependencies.
- `pyproject.toml` provides standardized project metadata and dependency declarations.
- `uv.lock` helps maintain reproducible dependency installations.
- Both approaches can run the same Python application.

## Further Reading

- [Python Documentation – venv](https://docs.python.org/3/library/venv.html)
- [Python Packaging Guide](https://packaging.python.org/)
- [uv Official Documentation](https://docs.astral.sh/uv/)
- [uv Projects](https://docs.astral.sh/uv/concepts/projects/)
- [pip Documentation](https://pip.pypa.io/en/stable/)
