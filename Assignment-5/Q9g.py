import re
def findlength(str):
    c=0
    for i in str:
        c+=1
    return c
def findlength2(str):
    length=len(re.findall(r'.',str))
    return length
def main():
    s=input("Enter a string:")
    print(f"length of the string is {findlength(s)}")
    print(f"length of the string is {findlength2(s)}")
if __name__=="__main__":
    main()