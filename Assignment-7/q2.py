def count_words_vowels(file):
    word_count=0
    vowel_count=0
    vowels="aeiouAEIOU"
    f=open(file,"r")
    for line in f:
        words=line.split()

        for w in words:
            if 65<=ord(w[0])<=90 or 97<=ord(w[0])<=122:
                if len(w)>1:
                   word_count+=1
            for i in w:
                if i in vowels:
                    vowel_count+=1
    
    return (word_count,vowel_count)
def main():
    fname=input("Enter file name:")
    v1,v2=count_words_vowels(fname)
    print(f"The number of words={v1} and vowels={v2} in {fname}")
if __name__=="__main__":
    main()
