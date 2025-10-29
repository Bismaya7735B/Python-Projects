def checkSymmetric(str):
    length=len(str)

    if length%2==0:
        mid=length//2
    else:
        mid=length//2+1

    start1=0
    start2=mid
    flag=True

    while(start1<mid and start2<length):
        if(str[start1]==str[start2]):
            start1+=1
            start2+=1
        else:
            flag=False
            break
    return  flag

def main():
    st=input("Enter any string:")
    v2=checkSymmetric(st)
    if v2:
        print("Symmetric")
    else:
        print("Not Symmetric")
if __name__=="__main__":
    main()

