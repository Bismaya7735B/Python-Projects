import math

def calculate_roots(a, b, c):
    discriminant = b**2 - 4*a*c

    if discriminant > 0:
        root1 = (-b + math.sqrt(discriminant)) / (2*a)
        root2 = (-b - math.sqrt(discriminant)) / (2*a)
        print("Two real roots:")
        print(f"Root 1: {round(root1,3)}")
        print(f"Root 2: {root2}")
    elif discriminant == 0:
        root = -b / (2*a)
        print("One root:")
        print(f"Root:{root}")
    else:
        print("No real roots.")

# Example values for a, b, and c
a = 3
b = 32
c = 18

calculate_roots(a, b, c)
