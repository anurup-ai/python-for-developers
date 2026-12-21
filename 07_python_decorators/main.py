import time

# Python Decorators
# Concept 1: Timer Decorator
print("~" * 50)
print("PYTHON DECORATORS: TIMER")
print("~" * 50)

def timer(func):

    def wrapper(*args, **kwargs):

        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print(f"Execution time: {end - start:.2f} seconds")

        return result

    return wrapper


@timer
def process_data():
    time.sleep(2)
    print("Data processing completed")


print("\nExample 1: Timer Decorator")
process_data()


# Concept 2: Parameterized Retry Decorator
print("~" * 50)
print("PYTHON DECORATORS: PARAMETERIZED RETRY")
print("~" * 50)


def retry(max_attempts=3, delay=1):

    def decorator(func):

        def wrapper(*args, **kwargs):

            for attempt in range(1, max_attempts + 1):

                try:
                    print(f"\nAttempt {attempt}")
                    result = func(*args, **kwargs)
                    return result

                except Exception as error:
                    print(f"Attempt failed: {error}")
                    time.sleep(delay)

        return wrapper

    return decorator


@retry(max_attempts=5, delay=2)
def process_payment():
    raise Exception("Payment service unavailable")


print("\nExample 2: Retry Decorator")

process_payment()

print("~" * 50)
print("PYTHON DECORATORS: TIMER & PARAMETERIZED RETRY")
print("~" * 50)

@timer
@retry(max_attempts=2, delay=1)
def process_payment():
    raise Exception("Payment service unavailable")


print("\nExample 3: Retry Decorator")

process_payment()