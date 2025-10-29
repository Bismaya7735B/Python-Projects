def selectionSort(l):
    for i in range(len(l)):
        position=i
        for j in range(i+1,len(l)):
            if l[position]>l[j]:
                position=j

            l[position],l[i]=l[i],l[position]
    return l
def selectionSort1(l):
    for i in range(len(l)):
        position=i
        for j in range(i+1,len(l)):
            if l[position]<l[j]:
                position=j
            if position!=i:
                l[position],l[i]=l[i],l[position]
    return l
def main():
    size=int(input("Enter the size of the list:"))
    l1=[int(input("Enter an element:")) for i in range(size)]
    print(l1)
    print(f"After sorting the list in ascending order {selectionSort(l1)}")
    print(f"After soritng the lis in descending order {selectionSort1(l1)}")
if __name__=="__main__":
    main()

