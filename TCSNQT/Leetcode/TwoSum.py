def twoSum(l1,t):
    for i in range(len(l1)):
        if l1[i]+l1[i+1]==t:
            return (i,i+1)
    return None
def main():
    l=[1,2,3,4]
    t=5
    print(f"Two Indexes whose sum is {t} are {twoSum(l,t)}")
if __name__=="__main__":
    main()