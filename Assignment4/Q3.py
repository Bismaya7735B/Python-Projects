def checkrange(a,l,h):
    if a in range(l,h):
        return 1
    else:
        return -1

l=1
h=10
a=11
v=checkrange(a,l,h)
if v==1:
    print("Found")
else:
    print("Not Found")