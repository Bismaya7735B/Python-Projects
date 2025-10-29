def merge_the_tools(s,k):
    l=[]
    n=0
    for i in range(len(s)//k):
        l.append(s[n:n+k])
        n+=k
    print(l)
    result = []
    for s in l:
        seen = set()
        new_string = []
        for char in s:
            if char not in seen:
                seen.add(char)
                new_string.append(char)
        result.append("".join(new_string))
    for i in result:
        print(i)
if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)