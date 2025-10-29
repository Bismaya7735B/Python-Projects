#Convert Integer to binary then swap the binary number then convert this binary to integer
def binary(n):
    s=''
    while n!=0:
        s=str(n%2)+s
        n=n//2
    return s
def swapBinary(st):
    a=list(st)
    for i in range(0,len(a)-1,2):
        a[i],a[i+1]=a[i+1],a[i]
    return a
def conevrtToInteger(n):
    a=list(n)
    result=0
    j=0
    for i in range(len(a)-1,-1,-1):
        result+=pow(2,j)*int(a[i])
        j+=1
    return result
def main():
    v=11
    print(f"Binary number of v = {binary(v)}")
    print(f"Swapped Binary number of v:")
    r=swapBinary(binary(v))
    r1=""
    for i in range(len(r)):
        print(int(r[i]),end="")
        r1+=r[i]
    print()
    print(f"Integer value of {r1}={conevrtToInteger(swapBinary(binary(v)))}")
if __name__=="__main__":
    main()