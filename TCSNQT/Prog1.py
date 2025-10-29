def fun(strq):
    s = ''
    i = 0
    while i < len(strq):
        count = 0
        j = 0  # Reset j to 0 for each iteration of the outer loop
        while j < len(strq):
            if strq[i] == strq[j]:
                count += 1
            j += 1
        if str(count) not in s and strq[i] not in s:
            s+=strq[i]+str(count)
        i += 1
    return s

if __name__ == "__main__":
    print(fun("aabcba"))