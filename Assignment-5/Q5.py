#check two strings are anagram or not
def check_Anagram(str1,str2):
    l1=len(str1)
    l2=len(str2)
    if l1!=l2:
        return  False
    elif l1==l2:
        for i in str1:
            if(str1.count(i)==str2.count(i)):
                continue
            else:
                return False
    return True

def isAnagram(str1,str2):
    if len(str1)!=len(str2):
        return False
    count1={}
    count2={}
    for ch in str1:
        count1[ch]=count1.get(ch,0)+1
    for ch in str2:
        count2[ch]=count2.get(ch,0)+1
    return  count1==count2

def main():

    while True:
        print("!-----------------WELCOME-----------------------!")
        choice = int(input("1 to Check Anagram:\n2 to Exit:\nEnter Your Choice:"))
        if choice==1:
            s = input("Enter any string:")
            s2 = input("Enter any string:")
            # v1=(check_Anagram(s,s2))
            v2 = (isAnagram(s, s2))
            if v2:
                print(f"{s} & {s2} are anagram to each other")
            else:
                print(f"{s} & {s2} are not anagram to each other")
        elif choice==2:
            print("Are you sure?")
            ch=input("Enter Y/y(Yes) N/n(No):")
            if ch=="y" or ch=="Y":
                break
    print("...................Thanks...........................")


if __name__=="__main__":
    main()