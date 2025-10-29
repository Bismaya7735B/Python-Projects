def is_symmetric(s):
    length=len(s)
    if length%2==0:
        mid=length//2
    else:
        mid=length//2+1
    start=0
    end=mid
    flag=True
    while(start<mid and end<length):
        if(s[start]==s[end]):
            start+=1
            end+=1
        else:
            flag=False
            break
    return flag

def main():
    str=input("Enter a string:")
    v=is_symmetric(str)
    if v:
        print(f"{str} is symmetric..")
    else:
        print(f"{str} is not symmetric")
if __name__=="__main__":
    main()