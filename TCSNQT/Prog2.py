def fun1(st):
    s1=""
    s2=st.upper()
    for i in s2:
        s1+=i+str(ord(i)-64)
    return s1.lower()

if __name__=="__main__":
    print(fun1("abc"))