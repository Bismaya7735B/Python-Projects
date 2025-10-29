import fact as f
def compute5(x,n):
    s=0
    for i in range(1,n+1):
        s+=pow(x,i)/f.fact(i)
    return s
a=int(input("Enter any integer:"))
b=int(input("Enter no. of terms:"))
print(f"The sum of the first n terms of the series s={compute5(a,b)}")