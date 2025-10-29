def takeInput(l1):
    size=int(input("Enter the size of list:"))
    #l1=[input("Enter an element:") for i in range(0,size)]
    for i in range(0,size):
        l1.append(input("Enter any element:"))
    return l1
def main():
    l2=[]
    print(takeInput(l2))
if __name__=="__main__":
    main()