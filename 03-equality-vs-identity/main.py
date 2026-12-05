# Concept 2: Equality vs Identity

print("~" * 50)
print("== VS IS: EQUALITY VS IDENTITY")
print("~" * 50)


# Example 1: Integer comparison

a = 100
b = 100

print("\nExample 1: Integer Comparison")
print(f"a == b : {a == b}")
print(f"a is b : {a is b}")


# Example 2: List comparison

list_a = [1, 2, 3]
list_b = [1, 2, 3]

print("\nExample 2: List Comparison")
print(f"list_a == list_b : {list_a == list_b}")
print(f"list_a is list_b : {list_a is list_b}")



# Example 3: Inspecting object identity using id()

list_a = [1, 2, 3]
list_b = [1, 2, 3]

print("\nExample 3: Object Identity")
print(f"list_a ID: {id(list_a)}")
print(f"list_b ID: {id(list_b)}")