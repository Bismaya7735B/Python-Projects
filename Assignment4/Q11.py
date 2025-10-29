# -*- coding: utf-8 -*-
"""
Created on Sat Jan 13 13:06:09 2024

@author: Jagseer Singh
"""
import math as m
# def factorial(n):
#     if (n==0):
#         return 1
#     else:
#         return n*factorial(n-1)
#
# x=float(input("Enter the Value of x: "))
# summ=0
# i=0
# term =x
# while (math.fabs(term))>1e-6:  #1e-6 means 10**(-6)
#     p=2*i+1
#     term = pow(-1,i)*((pow(x,p))/ factorial(p))
#     summ+=term
#     i+=1
# print(f"Value of sin({x}) is ",summ)
def sinval(x):
    summ=0
    i=0
    term=x
    while(m.fabs(term))>1e-6:
        p=2*i+1
        term=pow(-1,i)*pow(x,p)/m.factorial(p)
        summ+=term
        i+=1
    return summ
def main():
    num=float(input("Enter the value:"))
    print(f"Value pf sin({num}) is {sinval(num)}")
if __name__=="__main__":
    main()