#reversing each word of a string without reversing the string
def rev1(str):
    words=str.split(" ")
    s1=''
    for w in words:
        s=''
        for i in range(len(w)-1,-1,-1):
            s+=w[i]
        s1+=s+" "
    return s1

def main():
    s=input("Enter a string:")
    print(f"After reversing {rev1(s)}")

if __name__=="__main__":
    main()