def recursivesum(l,j):
    if j<0:
        return 0
    else:
        return l[j]+recursivesum(l,j-1)
def main():
    s=int(input("enter size of the list:"))
    l1=[int(input("Enter an element:")) for i in range(s)]
    index=s-1
    print(f"The summation of all elements is {recursivesum(l1,index)}")
if __name__=="__main__":
    main()
