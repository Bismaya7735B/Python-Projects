def checkPrime(n):
    for i in range(2,n):
        if n%i==0:
            return False
    return True

# a=int(input("Enter any numebr:"))
# print(checkPrime(a))
def main():
    start=int(input("Enter starting value:"))
    end=int(input("Enter end value:"))
    while(start<end):
        if(checkPrime(start)):
            print(start,end=" ")
        start+=1
if __name__=="__main__":
    main()