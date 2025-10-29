#count words to start with vowels
def countWords(str):
    str=str+" "
    count=0
    w=''
    for i in range(len(str)):
        if str[i]!=' ':
            w+=str[i]
        else:
            if w[0] in 'aeiouAEIOU':
                print(w)
                count+=1
            w=''
    return count
def countWords2(str):
    c=0
    w=str.split()
    for i in w:
        if i[0] in "aeiouAEIOU":
            print(i)
            c+=1
    return c
def main():
    s=input("Enter a sentence:")
    print(f"No. of words starts with vowels={countWords(s)}")
    print(f"No. of words starts with vowels={countWords2(s)}")
if __name__=="__main__":
    main()