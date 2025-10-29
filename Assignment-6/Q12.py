#using recusrion implement binary search
def binarysearch(l,li,hi,key):
    if li<=hi:
        mid=(li+hi)//2
        if l[mid]==key:
            return mid
        elif l[mid]<key:
            return binarysearch(l, mid+1, hi, key)
        else:
            return binarysearch(l, li, mid-1, key)

    else:
        return "Not"
def main():
    size=int(input("Enter no.of elements to be entered:"))
    l1=[int(input("Enter element:")) for i in range(size)]
    l1.sort()
    li=0
    hi=len(l1)-1
    print(l1)
    key=int(input("Enter the element to be searched:"))
    v=binarysearch(l1,li,hi,key)
    if v!="Not":
        print(f"{key} found at {v}")
    else:
        print(f"{key} not found")

if __name__=="__main__":
    main()
