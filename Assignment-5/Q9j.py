#count frequency of characters in a string
#way -1

def countFrequency1(str):
    str1 = str.lower()
    for char in range(ord('a'), ord('z')+1):
        count = str1.count(chr(char))
        if count > 0:
           print(f"{chr(char)}: {count}",end=" ")

    print("\n")

def countFrequency11(str1):
    for char in str1:
        count = str1.count((char))
        if count > 0:
           print(f"{(char)}: {count}",end=" ")

    print("\n")

def countFreq(str):
    p=[]
    for i in str:
        if (i,str.count(i)) not in p:
            p.append([i,str.count(i)])
    return p

def countF(str):
    dect1={}
    for i in str:
        if i!=" ":
            if i in dect1:
                dect1[i]+=1
            else:
                dect1[i]=1
    return dect1

def main():
    s=input("Enter a sentence:")
    print(countFreq(s))
    print(countF(s))
    countFrequency1(s)
    countFrequency11(s)

if __name__=="__main__":
    main()
