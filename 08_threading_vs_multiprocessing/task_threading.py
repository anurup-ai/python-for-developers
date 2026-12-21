from task import fetch_data, calculate_sum
import time
import threading


if __name__ == "__main__":

    # Example 1: I/O-Bound Threading
    print("\nExample 1: I/O-Bound Threading")

    start_time = time.time()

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

    end_time = time.time()

    print(f"I/O Execution Time: {end_time - start_time:.2f} seconds")


    # Example 2: CPU-Bound Threading
    print("\nExample 2: CPU-Bound Threading")

    start_time = time.time()

    threads = []

    for task in range(1, 4):

        thread = threading.Thread(
            target=calculate_sum,
            args=(task,)
        )

        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.time()

    print(f"CPU Execution Time: {end_time - start_time:.2f} seconds")