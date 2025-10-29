def sum_of_digits(n):
    s=0
    while n>0:
        d=n%10
        s+=d
        n//=10
    return s
a=int(input("Enter any integer:"))
print(f"The sum of the digits of an integer is={sum_of_digits(a)}")