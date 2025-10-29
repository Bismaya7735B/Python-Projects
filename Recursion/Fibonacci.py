def fibo(n):
    if n==1:
        return 0
    if n==2:
        return 1
    return fibo(n-1)+fibo(n-2)

def main():
    s=int(input("Enter no. of terms:"))
    l2=[]
    for i in range(1,s+1):
        l2.append(fibo(i))
    print(f"Fibonaaci series for {s} terms is {l2}")

if __name__=="__main__":
    main()