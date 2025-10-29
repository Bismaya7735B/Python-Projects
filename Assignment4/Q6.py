def checkpal(n):
    t=n
    r=0
    while n>0:
        d=n%10
        r=(r*10)+d
        n//=10
    if r==t:
        return True
    else:
        return False

a=123
print(checkpal(a))