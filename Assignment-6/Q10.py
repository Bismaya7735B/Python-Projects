#Using recusrsion multiply two number s using reapeated addition
def mul(a,b):
    if b==0:
        return 0
    else:
        return a+mul(a,b-1)

def main():
    x=int(input("Enter any number:"))
    y=int(input("Eter any number:"))
    print(f"Multiplication of {x} and {y} is {mul(x,y)} ")

if __name__=="__main__":
    main()


