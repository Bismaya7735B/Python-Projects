def wordsPrint(str1):
    str1+=" "
    words=[]
    w=''
    for i in range(len(str1)):
        if str1[i]!=' ':
            w+=str1[i]
        else:
            words.append(w)
            w=''
    return words
def main():
    sentence=input("enter a string:")
    print(f"The words in {sentence}. is {wordsPrint(sentence)}")

if __name__=="__main__":
    main()