#using recursion reverse a string
def revStr(str):
    if str=='':
        return ''
    else:
        return str[-1]+revStr(str[:-1])

def main():
    s=input("Enter a string:")
    print(f"The reversed string is {revStr(s)}")
if __name__=="__main__":
    main()