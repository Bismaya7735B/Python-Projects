def product(x,y):
    p=0
    for i in range(1,x+1):
        p+=y
    return p
a=int(input("Enter any integer:"))
b=int(input("Enter any integer:"))
print(f"Product={product(a,b)}")