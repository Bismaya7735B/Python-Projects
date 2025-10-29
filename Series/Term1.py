def compute1(n):
    s=0
    for i in range(1,n*2,2):
        s+=i
    return s
print(compute1(3))