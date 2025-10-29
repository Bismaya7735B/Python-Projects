a=90
b=60
g=0
for i in range(1,b+1):
    if (a%i==0 and b%i==0):
        g=i
print(f"The gcd of {a},{b} is {g}")