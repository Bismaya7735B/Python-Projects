#Using recusrsion find the nth fibbonacci number
def fibo(n):
    if n==1:
        return 0
    if n==2:
        return 1
    return fibo(n-1)+fibo(n-2)

def main():
    terms=int(input("Enter the no. of term:"))
    for i in range(1,terms+1):
        print(f"{fibo(i)} ",end="")
    print(f"The {terms}th Fibonacci number is {fibo(terms)}")


if __name__=="__main__":
    main()