def rotateed_patterns(n):
    for i in range(0,n):
        for j in range(0,n):
            if(i+j>=n-1):
                print("* ", end="")
            else:
                print("  ",end="")
        print()

a=int(input("Enter no. of rows in a:"))
rotateed_patterns(a)