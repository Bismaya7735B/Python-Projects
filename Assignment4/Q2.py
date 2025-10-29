def fact(n):
    f=1
    if n==0 or n==1:
        return 1
    elif n<0:
        return -1
    else:
        while(n>0):
            f*=n
            n-=1
    return f
def main():
    num=int(input("Enter any number:"))
    print(f"{num}!={fact(num)}")
if __name__=="__main__":
    main()

