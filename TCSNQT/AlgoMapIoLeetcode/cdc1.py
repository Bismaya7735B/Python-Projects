from itertools import product
def fun(l):
    s=sum(l)
    n=len(l)
    arr=[x for x in range (s)]
    r=list(product(arr,repeat=n))
    # for i in range(s+1):
    #     for j in range(s+1):
    #         for k in range(s+1):
    #             if i+j+k==s:
    #                 r.append([i,j,k])
    # if len(r)==0:
    #     return "No"
    # else:
    #     return "Yes"
    # for i in r:
    #     if sum(i)==s:
    #         return "Yes"
    #
    # return "No"
    return r
if __name__=="__main__":
    l=[1,1,1,1]
    print(f"{fun(l)}")