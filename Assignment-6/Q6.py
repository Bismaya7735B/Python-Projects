def fun1(n):
    l1=[]
    l2=[]
    for i in range(1,n+1):
        l1=[i*j for j in range(1,6)]
        l2.append(l1)
    return l2
def main():
    x=int(input("Enter the no. of list:"))
    print(fun1(x))
if __name__=="__main__":
    main()