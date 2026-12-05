# Python: venv vs uv

A practical comparison of Python's traditional `venv + pip` workflow with Astral's `uv` package and project manager.

## Objective

Compare two approaches to Python virtual environments and dependency management:

- **venv + pip** – Python's standard virtual environment and package installation workflow.
- **uv** – A fast, integrated Python package and project manager.

Both implementations use the same application dependencies to make the comparison meaningful.

## Project Structure

```text
01-python-venv-vs-uv/
│
├── venv-demo/
│   ├── main.py
│   └── requirements.txt
│
├── uv-demo/
│   ├── main.py
│   ├── pyproject.toml
│   └── uv.lock
│
├── benchmarks/
│   ├── benchmark-venv.sh
│   ├── benchmark-uv.sh
│   ├── benchmark-venv.ps1
│   └── benchmark-uv.ps1
│
└── README.md
```

**Note:** `.venv/` directories are generated during setup and should not be committed to GitHub.

## 1. Traditional Approach: venv + pip

### Windows PowerShell

Create the virtual environment:

```powershell
cd venv-demo

python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the application:

```powershell
python main.py
```

Deactivate:

```powershell
deactivate
```

### macOS / Linux

Create the virtual environment:

```bash
cd venv-demo

python3 -m venv .venv
```

Install dependencies:

```bash
.venv/bin/python -m pip install -r requirements.txt
```

Run the application:

```bash
.venv/bin/python main.py
```

Optional activation:

```bash
source .venv/bin/activate
```

## 2. Modern Approach: uv

uv is an integrated Python package and project manager. It handles virtual environments, dependency resolution, installation and lockfiles.

### Install uv

Windows PowerShell:

```powershell
winget install astral-sh.uv
```

macOS:

```bash
brew install uv
```

For other installation methods, refer to the [official uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

### Windows PowerShell

Synchronise dependencies:

```powershell
cd uv-demo

uv sync
```

Run the application:

```powershell
uv run main.py
```

### macOS / Linux

Synchronise dependencies:

```bash
cd uv-demo

uv sync
```

Run the application:

```bash
uv run main.py
```

No manual virtual environment activation is required.

### Important uv files

| File             | Purpose                                                  |
| ---------------- | -------------------------------------------------------- |
| `pyproject.toml` | Project metadata and direct dependencies                 |
| `uv.lock`        | Locked dependency versions and resolved dependency graph |
| `.venv/`         | Locally generated virtual environment                    |

## 3. Benchmarking

We use [Hyperfine](https://github.com/sharkdp/hyperfine) to measure the execution time of both workflows.

### Install Hyperfine

Windows:

```powershell
winget install sharkdp.hyperfine
```

macOS:

```bash
brew install hyperfine
```

Linux: Follow the [official Hyperfine installation instructions](https://github.com/sharkdp/hyperfine).

### Windows PowerShell

Run from the repository root:

```powershell
hyperfine --warmup 1 --runs 10 `
  'pwsh -File ./benchmarks/benchmark-venv.ps1' `
  'pwsh -File ./benchmarks/benchmark-uv.ps1'
```

PowerShell 7 is required to execute the scripts using `pwsh`.

### macOS / Linux

Run from the repository root:

```bash
chmod +x benchmarks/*.sh

hyperfine --warmup 1 --runs 10 \
  './benchmarks/benchmark-venv.sh' \
  './benchmarks/benchmark-uv.sh'
```

### What are we measuring?

Each benchmark script:

1. Removes the existing `.venv` directory.
2. Creates a fresh virtual environment.
3. Installs project dependencies.
4. Reports completion.

Hyperfine measures the total execution time of the complete setup workflow.

**Benchmark considerations:**

- Both implementations should use equivalent dependencies and Python versions.
- Package caches may affect installation times.
- Results depend on hardware, network conditions and package cache state.
- These benchmarks compare complete setup workflows, not just environment creation.

## 4. Key Differences

| Feature                   | venv + pip              | uv                  |
| ------------------------- | ----------------------- | ------------------- |
| Virtual environment       | Yes                     | Yes                 |
| Dependency installation   | pip                     | uv                  |
| Dependency declaration    | requirements.txt        | pyproject.toml      |
| Lockfile                  | Not built in            | uv.lock             |
| Dependency resolution     | pip                     | uv                  |
| Python version management | External/manual         | Built in            |
| Run without activation    | Manual interpreter path | uv run              |
| Performance               | Traditional workflow    | Optimised for speed |

## 5. Key Takeaways

- `venv` is a virtual environment tool, whereas `uv` provides a broader Python package and project management workflow.
- `uv` supports dependency resolution and lockfiles for reproducible environments.
- `uv sync` simplifies environment creation and dependency installation.
- `uv run` removes the need for manual environment activation.
- Hyperfine helps compare the setup time of both approaches.

**Remember:** uv can make environment and dependency management faster. It does not automatically make your Python application code execute faster.

## References

- [Python venv Documentation](https://docs.python.org/3/library/venv.html)
- [pip Documentation](https://pip.pypa.io/en/stable/)
- [uv Documentation](https://docs.astral.sh/uv/)
- [Hyperfine – Command-line Benchmarking Tool](https://github.com/sharkdp/hyperfine)
