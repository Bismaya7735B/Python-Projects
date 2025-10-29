def takeInput3(l1):
    l1=[]
    ele=0
    while(ele!=""):
        ele=input("Enter an element:")
        if ele!="":
            l1.append(ele)
    return l1
def takeInput22(l1):
    while True:
        data=input("Enter an element(or press enter to stop):")
        if data=="":
            break
        l1.append(data)
    return l1
def main():
    l2=[]
    print(takeInput22(l2))
if __name__=="__main__":
    main()