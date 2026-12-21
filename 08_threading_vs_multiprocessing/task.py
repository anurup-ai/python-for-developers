import time

def fetch_data(task_id):

    print(f"Fetching data for task {task_id}...")

    # Simulate API/network waiting time
    time.sleep(2)

    print(f"Task {task_id} completed")


def calculate_sum(task_id):

    print(f"Processing task {task_id}...")

    result = 0

    # CPU-intensive calculation
    for i in range(100_000_000):
        result += i

    print(f"Task {task_id} completed. Result: {result}")