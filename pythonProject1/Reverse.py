def rev(n):
    r=0
    if n<0:
        return "Please enter a positive number"
    else:
        while n>0:
         digit=n%10
         r=(r*10)+digit
         n//=10
    return r
a=int(input("Enter any integer:"))
print("After reversing the orders of digits the number is:",rev(a))
