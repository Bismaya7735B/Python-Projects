#Write a program to find the sum of the first n terms of the series fs=0!+1!+2!+3!+…+n!
#(n>=0)
import fact as f
def compute4(n):
    s=0
    if n>=0:
     for i in range(0,n):
         s+=f.fact(i)
     return s
    else:
        return -1

a=int(input("Enter no. of terms:"))
v1=compute4(a)
if v1==-1:
    print("Enter a positive integer..")
else:
    print(f"The sum of first {a} terms in the series fs={v1}")