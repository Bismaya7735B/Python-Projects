num1=int(input("Enter a positive integer:"))
num2=int(input("Enter a positive integer:"))
def check_divisibility(a,b):
    if (a>=0 and b>=0):
        if (a%b ==0 or b%a==0):
            print("True")
        else:
            print("False")
    else:
        print("Please enter a positive integer")

check_divisibility(num1,num2)