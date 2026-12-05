# Threading vs Multiprocessing in Python

Understand how Python handles concurrent execution by comparing sequential execution, threading, thread pools, multiprocessing, and process pools.

## 🎯 Learning Objectives

- Understand sequential execution.
- Learn how to create and manage threads manually.
- Use `ThreadPoolExecutor` for managing thread pools.
- Learn how to create and manage processes manually.
- Use `ProcessPoolExecutor` for managing process pools.
- Compare performance for I/O-bound and CPU-bound workloads.

## 📁 Project Structure

```text
08-threading-vs-multiprocessing/
│
├── task.py
├── sequential.py
├── threading_demo.py
├── thread_pool.py
├── multiprocessing_demo.py
└── process_pool.py
```

## 🧪 Workloads

This project uses two types of workloads to understand the differences between threading and multiprocessing.

### 1. I/O-Bound Workload

Simulates fetching data from an external service using `time.sleep()`.

```python
def fetch_data(task_id):
    print(f"Fetching data for task {task_id}...")
    time.sleep(2)
    print(f"Task {task_id} completed")
```

**Scenario:** Three independent tasks, each taking approximately 2 seconds.

### 2. CPU-Bound Workload

Simulates CPU-intensive computation using a Python loop.

```python
def calculate_sum(task_id):
    print(f"Processing task {task_id}...")
    result = 0
    for i in range(10_000_000):
        result += i
    print(f"Task {task_id} completed. Result: {result}")
```

**Scenario:** Three independent tasks, each performing 10 million additions.

## 🚀 Execution Approaches

### 1. Sequential Execution

Execute tasks one after another without concurrency.

**File:** `sequential.py`

- Tasks execute in sequence.
- Each task must finish before the next starts.
- Provides the baseline for performance comparison.

### 2. Threading

Create and manage threads manually using Python's `threading` module.

**File:** `threading_demo.py`

- Create multiple threads.
- Start threads using `start()`.
- Wait for completion using `join()`.
- Useful for I/O-bound workloads.

### 3. ThreadPoolExecutor

Use `ThreadPoolExecutor` from `concurrent.futures` to manage a pool of worker threads.

**File:** `thread_pool.py`

- Define the number of workers using `max_workers`.
- Submit tasks using `executor.map()`.
- Avoid manually creating and managing individual threads.
- Suitable for concurrent I/O operations.

### 4. Multiprocessing

Create and manage separate processes using Python's `multiprocessing` module.

**File:** `multiprocessing_demo.py`

- Create independent processes.
- Execute tasks using separate Python processes.
- Start processes using `start()`.
- Wait for completion using `join()`.
- Useful for CPU-bound workloads.

### 5. ProcessPoolExecutor

Use `ProcessPoolExecutor` from `concurrent.futures` to manage a pool of worker processes.

**File:** `process_pool.py`

- Define the number of workers using `max_workers`.
- Distribute tasks across processes.
- Manage process execution without manually creating each process.
- Suitable for CPU-intensive workloads.

## ▶️ How to Run

Run each script independently from the project directory.

```bash
python sequential.py

python threading_demo.py

python thread_pool.py

python multiprocessing_demo.py

python process_pool.py
```

**Note:** The multiprocessing examples use the `if __name__ == "__main__":` guard, which is important for safe process creation, particularly on macOS and Windows.

## 📊 Performance Comparison

Record the execution time for both workloads across all five approaches.

| Approach            | I/O-Bound | CPU-Bound |
| ------------------- | --------- | --------- |
| Sequential          | Measure   | Measure   |
| Threading           | Measure   | Measure   |
| ThreadPoolExecutor  | Measure   | Measure   |
| Multiprocessing     | Measure   | Measure   |
| ProcessPoolExecutor | Measure   | Measure   |

Actual execution times depend on hardware, Python version, operating system, and process startup overhead.

## 💡 Key Takeaways

- Sequential execution provides a performance baseline.
- Threading allows multiple I/O-bound tasks to make progress concurrently.
- Thread pools simplify thread management.
- In standard CPython builds, the Global Interpreter Lock (GIL) limits parallel execution of Python bytecode across threads.
- Multiprocessing uses separate processes, allowing CPU-bound tasks to execute in parallel across CPU cores.
- Process pools simplify process management, but introduce inter-process communication and startup overhead.

## 🛠️ Requirements

- Python 3.10+
- No external dependencies required.
- Uses Python standard library modules:
  - `threading`
  - `multiprocessing`
  - `concurrent.futures`
  - `time`

---

**Learn Python. Understand concurrency. Build like a developer.**
