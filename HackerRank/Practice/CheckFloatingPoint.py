def is_Valid_float(st):
    if len(st) == 0:
        return False

    valid_Chars = "0123456789.+-"

    if st[0] not in valid_Chars:
        return False

    has_digit = False
    has_dot = False
    digit_after_dot = False

    for i in range(len(st)):
        char = st[i]

        if char.isdigit():
            has_digit = True
            if has_dot:
                digit_after_dot = True
        elif char == ".":
            if has_dot:
                return False
            has_dot = True
        elif char in "-+":
            if i != 0 and st[i - 1] != ".":
                return False
        else:
            return False

    return has_digit and ( has_dot and digit_after_dot)

import re
def check_Valid_Float(st):
    pattern=r"^[+-]?[0-9]*\.[0-9]+$"
    return bool(re.match(pattern,st))

# data = input().split()
#
# T = int(data[0])
#
# test_cases = data[1:T + 1]
#
# for test_case in test_cases:
#     print(is_Valid_float(test_case))
def main():
    T=int(input("Enter the no. of test cases:"))
    for _ in range(T):
        s=input("Enter a floating point number:").strip()
        print(check_Valid_Float(s))
if __name__=="__main__":
    main()