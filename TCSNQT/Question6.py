"""
Example 1:
input: bbbaaababa
output:3 maximum no.s of a

Explanation:
From the given input
Dividing the strring into sets of 3 characters each

set1:{bbb}
set2:{aaa}
set3:{bab}
set4:{a} left over characters also as taken as another set

Among all the sets, set 2 has more  number of a's hence the output is 3
"""
def fun(str1,L):
    maximum,c=0,0
    for i in range(len(str1)):
        if i%L==0:
            maximum=max(maximum,c)
            c=0
        if str1[i]=="a":
            c+=1
        if c>maximum:
            maximum=c
    return maximum

def splitString(str1,n):
    chunks=[str1[i:i+n] for i in range (0,len(str1),n)]
    return chunks
def max_a_set(ch):
    max_a_count=0
    max_a_set=''
    for c in ch:
        a_count=c.count('a')
        if a_count>max_a_count:
            max_a_count=a_count
            max_a_set=c
    return max_a_count,max_a_set

if __name__=="__main__":
    # print(f"{fun("bbbaaababa",3)}")
    chunks=splitString("bbbaaababa",3)
    v1,v2=max_a_set(chunks)
    print(f"Chunks:{chunks}")
    print(f"Maximum 'a' count is {v1}\nMaximum_a_set is '{v2}' ")

