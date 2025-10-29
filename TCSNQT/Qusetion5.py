"""
Input:5244
output:160

Explanation:
From the above input

Product of the digits 5,2,4,4
5*2*4*4=160

"""

def fun(n):
    n1=str(n)
    v=1
    for i in n1:
        v *= int(i)

    return v

if __name__=="__main__":
    print(f"{fun(5244)}")

