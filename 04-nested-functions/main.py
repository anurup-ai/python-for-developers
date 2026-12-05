# Concept 3: Python Nested Functions

print("~" * 50)
print("PYTHON NESTED FUNCTIONS")
print("~" * 50)


# Example 1: Nested Function

def calculate_total(price):

    tax = 18

    # Inner function calculates tax using outer function variables
    def calculate_tax():
        return price * tax / 100

    # Calculate total price including tax
    total = price + calculate_tax()

    return total


result = calculate_total(1000)

print("\nExample 1: Basic Nested Function")
print(f"Original Price: 1000")
print(f"Tax Percentage: 18%")
print(f"Total Price: {result}")