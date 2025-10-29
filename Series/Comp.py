import fact as f
def compute2(x,n):
    v1=pow(x,n)/f.fact(n)
    return v1
a=int(input("Enter an integer:"))
b=int(input("Enter an integer:"))

print("The value =",compute2(a,b))