"""Write a function that takes a string as a parameter and returns a string with every successive repetitive
character replaced with a star(*). For example, ’hello’ is returned as ’he**o’.
"""
def removereapeats(str):
    rchar=''
    s=''
    for i in range(len(str)):
        if str[i] not in rchar:
            for j in range(i+1,len(str)):
                if str[i]==str[j]:
                    rchar+=str[i]
                    break
    for i in str:
        if i in rchar:
            s+='*'
        else:
            s+=i
    return s
print(removereapeats("hello"))