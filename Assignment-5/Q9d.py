import re
def checkPal(str):
    s=''
    for i in range(len(str)-1,-1,-1):
        s+=str[i]
    if s==str:
        return True
    return False

def checkpal1(str):
    return str[::-1]==str

def checkpal2(str):
    str2=""
    for i in str:
        str2=i+str2
    pal=re.match(str2,str)
    if pal:
        return True
    else:
        return False
def main():
    s=input("enter a string:")
    flag=checkPal(s)
    flag2=checkpal1(s)
    print(checkpal2(s))
    if flag:
        print(f"{s} is palindrome..")
    else:
        print(f"{s} is not palindrome..")
    if flag2:
        print(f"{s} is palindrome..")
    else:
        print(f"{s} is not palindrome..")

if __name__=="__main__":
    main()