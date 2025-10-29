def read_input():
    # Read the length of the array
    n = int(input().strip())

    # Read the elements of the array
    a = list(map(int, input().strip().split()))

    return n, a


# Example usage:
n, a = read_input()
print("Length of the array:", n)
print("Elements of the array:", a)


def is_brand_new_possible(n, a):
    if len(set(a)) == 1:
        return "NO"
    else:
        return "YES"

# Example usage:
n = 4
a = [1, 1, 1, 1]
print(is_brand_new_possible(n, a))  # Output: NO

n = 3
a = [3, 2, 2]
print(is_brand_new_possible(n, a))  # Output: YES
