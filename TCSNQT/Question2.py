def swap(x,y):
    return y,x
def main():
    n=int(input("Enter size of the list:"))
    l1=[]
    for i in range(n):
        i=int(input("Enter element in the list:"))
        l1.append(i)
    for i in l1:
        print(i,end=" ")
    print()
    l,r=0,len(l1)-1
    while l<r:
        while l<r and l1[l]!=0:
              l+=1
        while l<r and l1[r]==0:
            r-=1
        l1[l],l1[r]=l1[r],l1[l]
    for i in l1:
        print(i,end=" ")
if __name__=="__main__":
    main()