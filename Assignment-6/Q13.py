def length(str):
    if str=='':
        return 0
    else:
        return 1+length(str[1:])

def main():
    s=input("Enter a string:")
    print(f"Length of {s} is {length(s)}")

if __name__=="__main__":
    main()