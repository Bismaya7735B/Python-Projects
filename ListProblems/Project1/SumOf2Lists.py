"""Sum of 2 lists and storing it in a new list"""
def addlist(l1,l2):
    l3=[]
    for i in range(len(l1)):
        s=l1[i]+l2[i]
        l3.append(s)
    return l3

def sumofdiflenght(l1,l2):
    large=max(len(l1),len(l2))
    l3=[]
    for i in range(large):
        s=l1[i%len(l1)]+l2[i%len(l2)]
        l3.append(s)
    return l3
def main():
    print(sumofdiflenght([1,2,3],[3,4,5,9]))
if __name__=="__main__":
    main()
