a=int(input("Enter a value:"))
b=2
print(str("a")+"\t"+str("b")+"\t"+str("pow(a,b)"))
for i in range(1,a+1):
    print(f"{i}\t{b}","\t",pow(i,b))
    b+=1