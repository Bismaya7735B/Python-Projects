def closest_to_zero(l):
    m={}
    for i in l:
        m[i]=abs(i-0)
    l1=[]
    minm=min(m.values())
    for k,v in m.items():
        if v==minm:
            l1.append(k)
    return max(l1)
if __name__=="__main__":
    l=[23,-23,88,56,44]
    print(f"Closest to zero from {l} is {closest_to_zero(l)}")