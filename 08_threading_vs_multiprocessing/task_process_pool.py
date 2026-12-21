from task import fetch_data, calculate_sum
from concurrent.futures import ProcessPoolExecutor
import time


if __name__ == "__main__":

    # Example 5: I/O-Bound ProcessPoolExecutor
    print("\nExample 5: I/O-Bound ProcessPoolExecutor")

    start_time = time.time()

    with ProcessPoolExecutor(max_workers=3) as executor:
        executor.map(fetch_data, range(1, 4))

    end_time = time.time()

    print(f"I/O Execution Time: {end_time - start_time:.2f} seconds")


    # Example 6: CPU-Bound ProcessPoolExecutor
    print("\nExample 6: CPU-Bound ProcessPoolExecutor")

    start_time = time.time()

    with ProcessPoolExecutor(max_workers=3) as executor:
        executor.map(calculate_sum, range(1, 4))

    end_time = time.time()

    print(f"CPU Execution Time: {end_time - start_time:.2f} seconds")