def gcd(x,y):
    while y>0:
        x,y=y,x%y
    return x
a=int(input("Enter the 1st number:"))
b=int(input("Enter the 2nd number:"))
print(f"The GCD of {a},{b} is {gcd(a,b)}")