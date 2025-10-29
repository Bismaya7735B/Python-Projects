def lcase(str1):
    result=''
    try:
        assert len(str1)>0
        for i in str1:
            if 65<=ord(i)<=90:
                result+=chr(ord(i)+32)
            else:
                result+=i
    except:
        print("Error occurred")
    return result
def main():
    st=input("Enter a string:")
    print(f"After converting to lowercase {lcase(st)}")
if __name__=="__main__":
    main()
