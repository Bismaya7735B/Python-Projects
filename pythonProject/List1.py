l1=[-1,-3,-5,1,2]
def f(x):
    return (x**2)-x+5

(l1.sort(key=f,reverse=True))
print(l1)
l1.sort(key=f)
print(l1)