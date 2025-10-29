def validParenthisis(str1):
    stack=[]
    closeToOpen={ ")" : "(", "}" : "{", "]" : "["}

    for c in str1:
        if c in closeToOpen:
            if stack and stack[-1]==closeToOpen[c]:
                stack.pop()
            else:
                return False
        else:
            stack.append(c)
    return True if not stack  else False

def main():
    st=input("Enter paraenthisis:")
    print(f"{validParenthisis(st)}")
if __name__=="__main__":
    main()
