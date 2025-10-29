def pattern1(a):
    x=65
    for i in range(0,a):
       for j in range(0,a):
           if j<=i:
               print(chr(x),end=" ")
               x+=1
       print()
def main():
    a=int(input("Enter any number:"))
    pattern1(a)
if __name__=="__main__":
    main()