import fact as f
#Write a program to find the sum of the first n terms of the series
#s=x-x^3/3!+x^5/5!-x^7/7!+….
def series_sum(x, n):
    sum = 0
    for i in range(n):
        p = 2 * i + 1
        term = ((-1) ** i) * pow(x,p) / f.fact(p)
        sum += term
    return sum

# Test the function
a=int(input("Enter any integer:"))
b=int(input("Enter n0. of terms:"))
print(f"The sum of 1st n terms of series s={series_sum(a, b)}")