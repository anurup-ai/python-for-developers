# Concept 1: Mutable vs Immutable Objects

print("=" * 50)
print("MUTABLE VS IMMUTABLE OBJECTS")
print("=" * 50)


# Example 1: Immutable object (Integer)

a = 10
b = a

b = 20

print("\nExample 1: Integer")
print(f"a = {a}")
print(f"b = {b}")


# Example 2: Mutable object (List)

list_a = [1, 2, 3]
list_b = list_a

list_b.append(4)

print("\nExample 2: List")
print(f"list_a = {list_a}")
print(f"list_b = {list_b}")

# Example 3: Copy

list_a = [1, 2, 3]
list_b = list_a.copy()

list_b.append(4)

print("\nExample 3: Copy")
print(f"list_a = {list_a}")
print(f"list_b = {list_b}")