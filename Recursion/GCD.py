#GCD using recursion
def gcd(n,m):
    if m!=0:
        return  gcd(m,n%m)
    else:
        return n
def main():
    a=int(input("enter any number:"))
    b=int(input("enter any number:"))
    print(f"GCD of {a} & {b} is {gcd(a,b)}")
if __name__=="__main__":
    main()