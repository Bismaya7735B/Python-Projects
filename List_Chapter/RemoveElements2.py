def removeElements(l1):
    l2=[]
    for i in l1:
        for j in l1[l1.index(i)+1:]:
            if i==j:
                l1.remove(j)
    return l1
def main():
    s=int(input("Enter th esize of the list:"))
    l3=[input("Enter elements:") for i in range(0,s)]
    print(l3)
    print(removeElements(l3))
if __name__=="__main__":
    main()