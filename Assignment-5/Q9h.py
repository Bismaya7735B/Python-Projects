#check a string contains one aplhabet and one digit
import  re
def check1(str):
    flag1=False
    flag2=False
    for i in str:
        if i.isalpha():
            flag1=True
        if i.isdigit():
            flag2=True
    if flag1 and flag2:
        return True
    else:
        return False
def check2(str):#checking a string contains at least one digit and one alphabet or not using regular expression
    digits=len(re.findall(r'\d',str))
    alphabets=len(re.findall(r'[a-zA-Z]',str))
    print(digits,alphabets)
    if digits>=1 and alphabets>=1:
        return True
    return False
def main():
    s=input("Enter a string:")
    v=check2(s)
    if v:
        print(f"{s} contains at least one digit and one alphabet.")
    else:
        print(f"{s} not contains at lest one digit and one alphabet.")

if __name__=="__main__":
    main()