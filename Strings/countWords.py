#count words starts with vowels
def countWords(s):
    s=s.lower()+" "
    w=""
    count=0
    for i in range(0,len(s)):
        c=s[i]
        if c!=" ":
            w+=c
        else:
            c1=w[0]
            if  (w[0] == 'a' or w[0] == 'e' or w[0] == 'i' or w[0] == 'o' or w[0] == 'u'):
            #if len(w) > 0 and (w[0] == 'a' or w[0] == 'e' or w[0] == 'i' or w[0] == 'o' or w[0] == 'u'):
                print(w.title())
                count+=1
            w=""
    return count

str="He is an old man.Working in an field."
v=countWords(str)
print(f"Number of words starts with vowels={v}")
#print(w)
#count += 1
#w = ""