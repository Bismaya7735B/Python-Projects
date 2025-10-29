def biggestElement(l):
    large,secondlarge=0,0
    for i in range(len(l)):
        if large<l[i]:
            large=l[i]
        elif secondlarge<l[i] and large!=l[i]:
            secondlarge=l[i]

    return (large,secondlarge)
def main():
    size=int(input("Enter the size of the lsit:"))
    l1=[int(input("Enter element:")) for i in range(size)]
    print(l1)
    b1,b2=biggestElement(l1)
    print(f"The largest element is {b1}, second largest element is {b2}")
if __name__=="__main__":
    main()