# Concept 4: Python Scope - LEGB Rule

print("~" * 50)
print("PYTHON SCOPE: LEGB RULE")
print("~" * 50)


# Example 1: Local Scope

print("\nExample 1: Local Scope")
name = "Global Developer"

def greet():
    name = "Local Developer"
    print(f"Inside function: {name}")


greet()

print(f"Outside function: {name}")



# Example 2: Enclosing Scope

print("\nExample 2: Enclosing Scope")

def outer_function():

    message = "Hello from Outer Function"

    def inner_function():
        print(message)

    inner_function()


outer_function()



# Example 3: Global Scope

print("\nExample 3: Enclosing Scope")
company = "OpenAI"


def show_company():
    print(f"Company: {company}")


show_company()

print(f"Outside function: {company}")



# Example 4: Using the global keyword

print("\nExample 4: Using the global keyword")
counter = 10


def update_counter():
    global counter
    counter = 20


print(f"Before function call: {counter}")

update_counter()

print(f"After function call: {counter}")


# Example 5: Built-in Scope

print("\nExample 5: Built-in Scope")
numbers = [10, 20, 30, 40, 50]


def calculate_total():
    print(f"Total: {sum(numbers)}")
    print(f"Count: {len(numbers)}")
    print(f"Maximum: {max(numbers)}")
    print(f"Minimum: {min(numbers)}")


calculate_total()
