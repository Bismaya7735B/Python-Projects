def swap(a,b):
    a,b=b,a
    return a,b

x=3
y=6
x,y=(swap(x,y))
print(f"Value of x={x} and y={y}")