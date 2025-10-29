# Write a function to find the sum of the n terms of the following series:
# 1-x^2/2!+x^4/4!-x^6/6!+……+x^n/n!
import sys
import math
def series_sum1(x, n):
    sum = 1
    for i in range(1,n):
        p = 2 * i
        sum += pow(-1,i) * pow(x,p) / math.factorial(p)
        #sum += term
    return sum

# Test the function
def main():
    a=int(input("Enter any integer:"))
    b=int(input("Enter n0. of terms:"))
    print(f"The sum of 1st n terms of series s={series_sum1(a, b)}")
if __name__=="__main__":
    main()