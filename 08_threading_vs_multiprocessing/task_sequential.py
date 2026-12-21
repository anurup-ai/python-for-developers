from task import fetch_data, calculate_sum
import time

if __name__ == "__main__":

    # I/O-Bound Sequential Execution
    print("\nExample 1: I/O-Bound Sequential Execution")

    start_time = time.time()

    for task in range(1, 4):
        fetch_data(task)

    end_time = time.time()

    print(f"I/O Execution Time: {end_time - start_time:.2f} seconds")


    # CPU-Bound Sequential Execution
    print("\nExample 2: CPU-Bound Sequential Execution")

    start_time = time.time()

    for task in range(1, 4):
        calculate_sum(task)

    end_time = time.time()

    print(f"CPU Execution Time: {end_time - start_time:.2f} seconds")