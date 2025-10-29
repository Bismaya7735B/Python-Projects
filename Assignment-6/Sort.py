def sort(l):
    for i in range(len(l)):
        for j in range(len(l)-1):
            if l[j]>l[j+1]:
               l[j],l[j+1]=l[j+1],l[j]
    return l
def main():
    list1=list(eval(input("Enter elements:")))
    print(sort(list1))
if __name__=="__main__":
    main()