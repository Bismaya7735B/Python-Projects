def pattern(n):
    for i in range(1,n+1):
        for j in range(1,n+1):
            if i==1 or i==j or j==1:
                print("* ",end="")
            elif i==2 and j%2==0:
                print("* ",end="")
            elif i==3 and j%3==0:
                print("* ",end="")
            elif i==4 and (j==2 or j%4==0):
                print("* ",end="")
            elif i==5 and j%5==0:
                print("* ",end="")
            elif i==6 and 6%j==0:
                print("* ",end="")
            elif i==8 and (j%2==0 and j<n//2):
                print("* ",end="")
            elif i==n-1 and (j%3==0 and j<n//2):
                print("* ",end="")
            elif i==n and (j==2 or j==n//2):
                print("* ",end="")
            else:
                print("  ",end="")
        print()

a=10
pattern(a)
# * * * * * * * * * *
# * *   *   *   *   *
# *   *     *     *
# * *   *       *
# *       *         *
# * * *     *
# *           *
# * *   *       *
# *   *           *
# * *     *         *
