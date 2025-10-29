def checkcoprime(x,y):
    gcd=0
    for i in range(1,x+1):
        if x%i==0 and y%i==0:
            gcd=i
    return gcd
a=int(input("Enter any integer:"))
b=int(input("Enter any integer:"))
v=checkcoprime(a,b)
if v==1:
    print("Co-Prime")
else:
    print("Not Co-Prime")