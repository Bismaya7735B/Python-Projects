def perfect(n):
    sum=0
    for i in range(1,n):
        if n%i==0:
           sum+=i
    return sum
#for i in range(1,500):
#    if(perfect(i)==i):
#        print(i)
start=1
end=500
while(start<end):
    if(perfect(start)==start):
        print(start)
    start+=1