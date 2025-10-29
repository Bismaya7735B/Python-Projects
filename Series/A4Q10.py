# 1-x^2/2!+x^4/4!-x^6/6!+……+x^n/n!
import fact as f
def series_sum1(x, n):
    sum = 0
    for i in range(n):
        p = 2 * i
        term = ((-1) ** i) * pow(x,p) / f.fact(p)
        sum += term
    return sum

# Test the function
a=int(input("Enter any integer:"))
b=int(input("Enter no. of terms:"))
print(f"The sum of 1st n terms of series s={series_sum1(a, b)}")