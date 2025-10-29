def fun(s1,s2):
    try:
        assert len(s1)>0 and len(s2)>0
        index=s1.rfind(s2)

        if index >-1:
            print(f"Match found at {index}")
        else:
            print("No  match found")
    except:
        print("Exception occurred ")
def main():
    string1=input("Enter the string:")
    string2=input("Enter a string to search:")
    fun(string1,string2)
if __name__=="__main__":
    main()
