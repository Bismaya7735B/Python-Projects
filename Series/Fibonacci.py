a=0
b=1
term=int(input("Enter the no. of terms:"))
c=0
for i in range(1,term+1):
    print(a,",",end="")
    c=a+b
    a=b
    b=c
