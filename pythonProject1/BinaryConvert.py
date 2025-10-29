
def binaryConversion(N):
 s = ''
 if N>0:
     while N>0:
         s=str(N%2)+s
         N//=2
     return s
 else:
     return " "

a=int(input("Enter any integer:"))
v=binaryConversion(a)
if v==" ":
    print("Enter a positive number..")
else:
    print(f"The binary conversion of {a} is",v)

