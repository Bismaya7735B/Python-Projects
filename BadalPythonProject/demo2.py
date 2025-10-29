n=int(input("Enter an number:"))
sum=0
if 0 <= n <= 1000:
    while(n>0):
        lastdigit=n%10
        sum=sum+lastdigit
        n//=10
    print(f"Sum of the number's digits ={sum}")
else:
    print("Enter a number between 0 to 1000")