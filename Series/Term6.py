"""
#Write a program to find the sum of the first n terms of the series
#s=x-x^3/3!+x^5/5!-x^7/7!+….
"""
import math as m
def fun(x,n):
    s=1
    for i in range(1,n):
        p=2*i
        s+=(-1)**i*pow(x,p)/m.factorial(p)
    return s
def main():
    x=int(input("Enter a value:"))
    n=int(input("Enter no. of terms:"))
    print(f"The sum of 1st {n} terms for {x} is {fun(x,n)}")

if __name__=="__main__":
    main()