#Write a program to compute the sum of the first n terms (n>=1) of the series.
#S=1-3+5-7+9- ………
def compute2(n):
        s = 0
        c = 0
        for i in range(1, n * 2, 2):
            s += ((-1) ** c) * i
            c += 1
        return s


def compute3(n):
    s = 0
    for i in range(0, n):
        c=2*i
        s += ((-1) ** c) * i
        #c += 1
    return s

def main():
    a = int(input("Enter the no. of terms:"))
    value1 = compute2(a)
    value2=compute3(a)
    print("Sumation of 1st n terms=", value1,value2)
if __name__=="__main__":
    main()
