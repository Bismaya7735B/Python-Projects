def default_dict(m,n):
    result={}
    for i in n:
        if i in m:
            indices=[index for index,value in enumerate(m) if value ==i]
            result[i]=indices
        else:
            result[i]=-1


    return result
if __name__=="__main__":
    print(default_dict(["a","b","a","a","b"],["a","b","c"]))