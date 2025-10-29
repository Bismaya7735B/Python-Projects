def perfect(n):
    sum=0
    for i in range(1,n):
        if n%i==0:
           sum+=i
    return sum
a=7
v=perfect(a)
if v==a:
    print("Perfect")
else:
    print("Not Perfect")