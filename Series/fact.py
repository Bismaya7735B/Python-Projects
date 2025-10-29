def fact(n):
    f=1
    if n>=0:
        for i in range(1,n+1):
            f*=i
    else:
        return -1
    return f
if __name__=="__main__":
    a=int(input("Enter any integer:"))
    v=fact(a)
    if v==-1:
       print("Enter no negative integer")
    else:
       print(v)