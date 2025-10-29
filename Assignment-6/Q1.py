def removeDupes(l1):
    l2=[]
    for i in l1:
        if i not in l2:
            l2.append(i)
    return l2

#way-2
def removeDupes1(l1):
    for i in l1:
        for j in l1[l1.index(i)+1:]:
            if i==j:
                l1.remove(j)
    return l1

def main():
    size = int(input("Enter the size of list:"))
    l3=[input("Enter an element:") for i in range(0,size)]
    print(l3)
    print(removeDupes(l3))
    print(removeDupes1(l3))
if __name__=="__main__":
    main()