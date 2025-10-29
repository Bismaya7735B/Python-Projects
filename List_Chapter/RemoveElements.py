def removeElements(l1):
    l2=[]
    for i in l1:
        if i not in l2:
            l2.append(i)
    return l2
def main():
    s=int(input("Enter th esize of the list:"))
    l3=[input("Enter elements:") for i in range(0,s)]
    print(l3)
    print(removeElements(l3))
if __name__=="__main__":
    main()