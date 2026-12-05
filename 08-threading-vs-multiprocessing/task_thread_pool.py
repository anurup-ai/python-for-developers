from task import fetch_data, calculate_sum
from concurrent.futures import ThreadPoolExecutor
import time


if __name__ == "__main__":

    # Example 3: I/O-Bound ThreadPoolExecutor
    print("\nExample 3: I/O-Bound ThreadPoolExecutor")

    start_time = time.time()

    with ThreadPoolExecutor(max_workers=3) as executor:
        executor.map(fetch_data, range(1, 4))

    end_time = time.time()

    print(f"I/O Execution Time: {end_time - start_time:.2f} seconds")


    # Example 4: CPU-Bound ThreadPoolExecutor
    print("\nExample 4: CPU-Bound ThreadPoolExecutor")

    start_time = time.time()

    with ThreadPoolExecutor(max_workers=3) as executor:
        executor.map(calculate_sum, range(1, 4))

    end_time = time.time()

    print(f"CPU Execution Time: {end_time - start_time:.2f} seconds")