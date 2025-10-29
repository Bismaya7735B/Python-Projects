def findsum(N):
    sum=0
    for i in range(1,N):
        if i%3==0 or i%5==0:
            sum+=i
    return sum

a=15
print("Sum=",findsum(a))