# Concept 3: Python Nested Function
def calculate_total(price):

    tax = 18

    def calculate_tax():
        return price * tax / 100

    total = price + calculate_tax()

    return total


result = calculate_total(1000)

print(result)