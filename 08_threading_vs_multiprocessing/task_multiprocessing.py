from task import fetch_data, calculate_sum
import time
import multiprocessing


if __name__ == "__main__":

    # Example 4: I/O-Bound Multiprocessing
    print("\nExample 4: I/O-Bound Multiprocessing")

    start_time = time.time()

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

    end_time = time.time()

    print(f"I/O Execution Time: {end_time - start_time:.2f} seconds")


    # Example 5: CPU-Bound Multiprocessing
    print("\nExample 5: CPU-Bound Multiprocessing")

    start_time = time.time()

    processes = []

    for task in range(1, 4):

        process = multiprocessing.Process(
            target=calculate_sum,
            args=(task,)
        )

        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    end_time = time.time()

    print(f"CPU Execution Time: {end_time - start_time:.2f} seconds")