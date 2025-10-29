#Removing duplicates from words in a string
def removeDupes(str):
    s1=''
    words=str.split(" ")
    for w in words:
        s=''
        for i in w:
            if i not in s:
                s+=i
        s1+=s+" "
    return s1
def main():
    snt=input("Enter a string:")
    print(f"After removing duplicates string is '{removeDupes(snt)}'")

if __name__=="__main__":
    main()