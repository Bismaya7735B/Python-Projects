def deleteString(str,i):
    return str[:i]+str[i+1:]

def dString(str,m):
    s=''
    for j in range(len(str)):
        if j==m:
            #s+=''
            continue
        else:
            s+=str[j]
    return s
s1='I am a good boy'
index=3
print(deleteString(s1,index))
print(dString(s1,index))

