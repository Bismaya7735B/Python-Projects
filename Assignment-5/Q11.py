def ucase(str1):
    result=''
    try:
        assert len(str1)>0
        for i in str1:
            if 97<=ord(i)<=122:
                result+=chr(ord(i)-32)
            else:
                result+=i
    except:
        print("Error occurred")
    return result
def main():
    st=input("Enter a string:")
    print(f"After converting to uppercase {ucase(st)}")
if __name__=="__main__":
    main()
