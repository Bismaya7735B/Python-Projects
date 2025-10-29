def num_pyramid(m):
    num=1
    for i in range(0,m):
        for j in range(0,m):
            if i+j>=m:
                print(num,end=" ")
                num+=1
            else:
                print(" ",end=" ")
        print()
a=int(input("Enter the value of a:"))
num_pyramid(a)