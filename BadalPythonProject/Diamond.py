def hollow_diamond(n):
    for i in range(1,n+1):
        for j in range(n-i,0,-1):
            print(" ",end="")
        for j in range(1,2*i+1):
            if j==1 or j==2*i:
                print("*",end="")
            else:
                print(" ",end="")
        print()
    for i in range(n-1,0,-1):
        for j in range(0,n-i):
            print(" ",end="")
        for j in range(1,2*i+1):
            if j==1 or j==2*i:
                print("*",end="")
            else:
                print(" ",end="")
        print()

a=int(input("Enter value of a:"))
hollow_diamond(a)