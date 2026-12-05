# Concept 5: Argument Packing
print("\nStatic Arguments")
def add(a, b):
    return a + b

print(add(10, 20))

print("\nPositional Arguments")
def add(*args):
    print(args)
    return sum(args)
print(add(10, 20))
print(add(10, 20, 30))
print(add(10, 20, 30, 40))

print("\nKeyword Arguments")
def create_user(**kwargs):
    print(kwargs)

create_user(
    name="John",
    age=30,
    city="London"
)

print("\nPositional & Keyword Arguments")
def user_details(*args, **kwargs):

    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)


user_details(
    "John",
    30,
    city="London",
    profession="Developer"
)