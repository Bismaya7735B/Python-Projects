"""
Given an integer array of size N the task is to find the count of  elements whose value is greater than all of its prior
elements.
Note:1st element of the array should be considered in the count of the result
"""

def fun(l1):
    c=1
    for i in range(1,len(l1)):
        j=0
        if j<i and l1[i]>l1[j]:
            j+=1
            c+=1
        j=0
    return  c
if __name__=="__main__":
    v=fun([7,4,8,2,9])
    v1=fun([3,4,5,8,9])
    print(v,v1)