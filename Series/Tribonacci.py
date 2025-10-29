a,b,c=0,1,2
d=0
term=int(input("Enter the no. of terms:"))
for i in range(1,term+1):
    print(b,",",end="")
    d=a+b+c
    a=b
    b=c
    c=d