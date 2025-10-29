def cumlativeSum(l1):
    l2=[]
    s=0
    # for i in l1:
    #     s+=i
    #     l2.append(s)
    for i in range(len(l1)):
        k=l1[:i+1]
        l2.append(sum(k))
    return l2
def main():
    s=int(input("Enter the size of the list:"))
    l3=[int(input("Enter an element:")) for i in range(0,s)]
    print(l3)
    print(cumlativeSum(l3))
if __name__=="__main__":
    main()