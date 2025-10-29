#string reverse without reversing words
def reverse1(str):
    result=''
    w=str.split(' ')
    for i in range(len(w)-1,-1,-1):
        result+=w[i]+" "
    return result
def reverse2(str):
    w=''
    result=''
    for i in range(len(str)):
        if str[i]!=' ':
            w+=str[i]
        else:
            result=w+result
            w=''
    result=w+" "+result
    return result
def main():
    s="hello students"
    print(reverse1(s))
    print(reverse2(s))
if __name__=="__main__":
    main()