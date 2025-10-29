def num_pyramid(n):
    for i in range(n):
        for j in range(i):
            print(i,end=" ")
        print()
a=int(input("Enter the no. of rows:"))
num_pyramid(a)