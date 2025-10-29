def linearSearch(l,key):
    for i in range(len(l)):
        if l[i]==key:
            return (i,True)

    return (-1,False)
def main():
    size=int(input("Enter the size of the lsit:"))
    l1=[int(input("Enter an element:")) for i in range(size)]
    print(l1)
    key=int(input("Enter the key to be searched:"))
    index,v1=linearSearch(l1,key)
    print(v1,index)
    if v1:
        print(f"{key} is found at {index} index.")
    else:
        print(f"{key} is not found.")
if __name__=="__main__":
    main()
