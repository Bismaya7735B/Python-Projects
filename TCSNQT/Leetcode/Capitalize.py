def cap(s):
    new=s.split()
    for i in range(len(new)):
        word=list(new[i])
        if 97<=ord(word[0])<=122:
            word[0]=chr(ord(word[0])-32)
        new[i]=''.join(word)
    return " ".join(new)
def cap1(s):
    new=s.split()
    for i in range(len(new)):
        word=list(new[i])
        word[0]=word[0].upper()
        new[i]=''.join(word)
    return " ".join(new)
def solve(s):
    new=s.split(" ")
    result=''
    for i in new:
        result+=i.capitalize()+' '
    return result
if __name__=="__main__":
    print(cap("132 456 wq m e"))
    print(solve("123 456 wq m e"))
    print(cap1("123 456 wq m e"))