#contionious number pyramid

def num_pyramid_continious(n):
    num = 1
    for i in range(n):
        for j in range(i):
            print(num,end=" ")
            num+=1
        print()
a=int(input("Enter the no. of rows:"))
num_pyramid_continious(a)