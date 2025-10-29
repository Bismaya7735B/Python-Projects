def wordrev(str):
    String=[]
    newSt=""
    for i in str:
        if i!=" ":
            newSt=i+newSt
        else:
            String.append(newSt)
            newSt=""
    return " ".join(String)

if __name__=="__main__":
    print(wordrev("Java Programming "))