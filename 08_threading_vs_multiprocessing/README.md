# Threading vs Multiprocessing in Python

This project demonstrates how Python handles concurrent execution by comparing **Sequential Execution, Threading, ThreadPoolExecutor, Multiprocessing, and ProcessPoolExecutor**.

It uses two types of workloads — I/O-bound and CPU-bound — to understand how different concurrency approaches affect execution time and performance.

## Learning Objectives

By running this project, you will learn:

- The difference between sequential and concurrent execution.
- How to create and manage threads using Python's `threading` module.
- How to use `ThreadPoolExecutor` to manage worker threads.
- How to create and manage processes using Python's `multiprocessing` module.
- How to use `ProcessPoolExecutor` to manage worker processes.
- The difference between I/O-bound and CPU-bound workloads.
- How the Global Interpreter Lock (GIL) affects Python threading.
- When to use threading versus multiprocessing.
- How to benchmark different execution approaches.

## Prerequisites

- Python 3.10 or later recommended.
- Basic understanding of Python functions.
- Understanding of loops and function arguments.
- No external libraries required.

The project uses Python standard library modules:

- `time`
- `threading`
- `multiprocessing`
- `concurrent.futures`

Check your Python version:

```bash
python --version
```

## Project Structure

```text
08_threading_vs_multiprocessing/
│
├── task.py
├── task_sequential.py
├── task_threading.py
├── task_thread_pool.py
├── task_multiprocessing.py
└── task_process_pool.py
```

### File Description

| File                      | Description                                                  |
| ------------------------- | ------------------------------------------------------------ |
| `task.py`                 | Contains shared I/O-bound and CPU-bound tasks.               |
| `task_sequential.py`      | Executes tasks sequentially.                                 |
| `task_threading.py`       | Demonstrates manual thread creation and management.          |
| `task_thread_pool.py`     | Demonstrates concurrent execution using ThreadPoolExecutor.  |
| `task_multiprocessing.py` | Demonstrates manual process creation and management.         |
| `task_process_pool.py`    | Demonstrates concurrent execution using ProcessPoolExecutor. |

## Understanding the Workloads

This project uses two workloads to compare execution strategies.

### 1. I/O-Bound Workload

**Function:** `fetch_data()`

```python
def fetch_data(task_id):

    print(f"Fetching data for task {task_id}...")

    # Simulate API/network waiting time
    time.sleep(2)

    print(f"Task {task_id} completed")
```

This function simulates fetching data from an external service.

The `time.sleep(2)` statement represents waiting time, similar to:

- API requests
- Database queries
- File operations
- Network communication

**Scenario:**

- 3 independent tasks.
- Each task waits approximately 2 seconds.
- Total sequential waiting time is approximately 6 seconds.

Since the tasks spend most of their time waiting, concurrent execution can significantly reduce the overall execution time.

### 2. CPU-Bound Workload

**Function:** `calculate_sum()`

```python
def calculate_sum(task_id):

    print(f"Processing task {task_id}...")

    result = 0

    # CPU-intensive calculation
    for i in range(100_000_000):
        result += i

    print(f"Task {task_id} completed. Result: {result}")
```

This function performs a CPU-intensive calculation by adding numbers using a Python loop.

**Scenario:**

- 3 independent tasks.
- Each task performs 100 million iterations.
- Each task calculates the sum from 0 to 99,999,999.

Expected result for each task:

```text
4999999950000000
```

This workload requires significant CPU processing rather than waiting for external operations.

## Execution Approaches

### 1. Sequential Execution

**File:** `task_sequential.py`

Sequential execution runs one task after another.

```python
for task in range(1, 4):
    fetch_data(task)
```

**How it works:**

1. Task 1 starts and completes.
2. Task 2 starts and completes.
3. Task 3 starts and completes.

The next task begins only after the previous task finishes.

**Characteristics:**

- Simple execution model.
- No concurrency.
- Provides a performance baseline.
- Suitable for tasks that must execute in sequence.

### 2. Threading

**File:** `task_threading.py`

Python's `threading` module allows multiple threads to execute within the same process.

```python
threads = []

for task in range(1, 4):

    thread = threading.Thread(
        target=fetch_data,
        args=(task,)
    )

    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()
```

**How it works:**

1. Create three threads.
2. Start each thread using `start()`.
3. Each thread executes the assigned function.
4. Use `join()` to wait for all threads to complete.

**Characteristics:**

- Threads share the same process memory.
- Lightweight compared to separate processes.
- Particularly useful for I/O-bound workloads.
- In standard GIL-enabled CPython, threads do not generally execute Python bytecode in parallel across multiple CPU cores.

### 3. ThreadPoolExecutor

**File:** `task_thread_pool.py`

`ThreadPoolExecutor` from the `concurrent.futures` module simplifies thread management.

```python
with ThreadPoolExecutor(max_workers=3) as executor:
    executor.map(fetch_data, range(1, 4))
```

**How it works:**

1. Create a thread pool with three workers.
2. Submit tasks using `executor.map()`.
3. The executor distributes tasks across available workers.
4. The context manager waits for submitted work to finish.

**Characteristics:**

- Simplifies thread creation and management.
- Supports configurable worker counts.
- Reduces manual thread-management code.
- Particularly useful for concurrent I/O operations.

### 4. Multiprocessing

**File:** `task_multiprocessing.py`

Python's `multiprocessing` module creates separate processes to execute tasks.

```python
processes = []

for task in range(1, 4):

    process = multiprocessing.Process(
        target=fetch_data,
        args=(task,)
    )

    processes.append(process)
    process.start()

for process in processes:
    process.join()
```

**How it works:**

1. Create separate processes.
2. Assign a task to each process.
3. Start each process using `start()`.
4. Wait for all processes using `join()`.

**Characteristics:**

- Each process has its own Python interpreter and memory space.
- Can execute Python code in parallel across CPU cores.
- Particularly useful for CPU-bound workloads.
- Has higher startup and memory overhead than threading.
- Data sharing and communication between processes require additional mechanisms.

### 5. ProcessPoolExecutor

**File:** `task_process_pool.py`

`ProcessPoolExecutor` manages a pool of worker processes.

```python
with ProcessPoolExecutor(max_workers=3) as executor:
    executor.map(calculate_sum, range(1, 4))
```

**How it works:**

1. Create a process pool with three workers.
2. Submit tasks using `executor.map()`.
3. The executor distributes work across processes.
4. The context manager waits for submitted tasks to finish.

**Characteristics:**

- Simplifies process management.
- Supports parallel CPU execution.
- Configurable worker count.
- Suitable for CPU-intensive workloads.
- Introduces process startup and inter-process communication overhead.

## How to Run

Run each script independently from the project root directory.

### 1. Sequential Execution

```bash
python task_sequential.py
```

### 2. Threading

```bash
python task_threading.py
```

### 3. ThreadPoolExecutor

```bash
python task_thread_pool.py
```

### 4. Multiprocessing

```bash
python task_multiprocessing.py
```

### 5. ProcessPoolExecutor

```bash
python task_process_pool.py
```

**Important:** The multiprocessing examples use:

```python
if __name__ == "__main__":
```

This guard is important for safe process creation, particularly on Windows and macOS.

Also, execute the scripts from the project directory so Python can locate `task.py`.

## Performance Comparison

Record the execution time for both workloads across all five approaches.

| Approach            | I/O-Bound | CPU-Bound |
| ------------------- | --------- | --------- |
| Sequential          | Measure   | Measure   |
| Threading           | Measure   | Measure   |
| ThreadPoolExecutor  | Measure   | Measure   |
| Multiprocessing     | Measure   | Measure   |
| ProcessPoolExecutor | Measure   | Measure   |

Actual execution times depend on:

- CPU architecture and number of cores.
- Available memory.
- Python version.
- Operating system.
- Process startup overhead.
- System load.

For meaningful comparisons, run each approach multiple times under similar conditions.

## Threading vs Multiprocessing

| Feature              | Threading                                  | Multiprocessing                  |
| -------------------- | ------------------------------------------ | -------------------------------- |
| Execution unit       | Thread                                     | Process                          |
| Memory               | Shared within process                      | Separate process memory          |
| Creation overhead    | Lower                                      | Higher                           |
| Communication        | Easier through shared memory               | Requires IPC or other mechanisms |
| CPU parallelism      | Limited by GIL in standard CPython         | Supports parallel execution      |
| I/O-bound tasks      | Excellent choice                           | Can work, but often unnecessary  |
| CPU-bound tasks      | Usually less effective in standard CPython | Generally better                 |
| Resource consumption | Usually lower                              | Usually higher                   |

## ThreadPoolExecutor vs ProcessPoolExecutor

Both executors provide a convenient interface through `concurrent.futures`.

| Feature          | ThreadPoolExecutor                      | ProcessPoolExecutor                       |
| ---------------- | --------------------------------------- | ----------------------------------------- |
| Worker type      | Threads                                 | Processes                                 |
| Best suited for  | I/O-bound workloads                     | CPU-bound workloads                       |
| Memory sharing   | Shared process memory                   | Separate process memory                   |
| GIL limitations  | Applies to standard GIL-enabled CPython | Avoids a single shared GIL across workers |
| Startup overhead | Lower                                   | Higher                                    |
| Use case         | Concurrent API calls                    | Parallel data processing                  |

## Understanding the GIL

The **Global Interpreter Lock (GIL)** is a mechanism in standard CPython that allows only one thread at a time to execute Python bytecode within a given interpreter.

This has important implications:

**For I/O-bound tasks:**

- Threads can make progress while other threads wait for I/O.
- The GIL is released around many blocking I/O operations.
- Threading can improve overall execution time.

**For CPU-bound tasks:**

- Multiple threads generally cannot execute Python bytecode in parallel in a standard GIL-enabled CPython interpreter.
- Multiprocessing allows multiple processes to execute independently.
- CPU-intensive workloads can benefit from multiple CPU cores.

Note: Python also supports free-threaded CPython builds, which can run without the traditional GIL. Their behavior and performance characteristics differ.

## Key Takeaways

- Sequential execution runs tasks one after another.
- Threading is particularly effective for I/O-bound workloads.
- ThreadPoolExecutor simplifies thread management.
- Multiprocessing allows CPU-bound tasks to execute in parallel.
- ProcessPoolExecutor simplifies process management.
- Threads share memory, while processes have separate memory spaces.
- The GIL affects CPU-bound multithreading in standard CPython.
- Choosing the right execution strategy depends on the workload.

## Further Reading

- [Python Documentation – threading](https://docs.python.org/3/library/threading.html)
- [Python Documentation – multiprocessing](https://docs.python.org/3/library/multiprocessing.html)
- [Python Documentation – concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html)
- [Python Documentation – Global Interpreter Lock](https://docs.python.org/3/glossary.html#term-global-interpreter-lock)

---

**Learn Python. Understand concurrency. Build like a developer.**
