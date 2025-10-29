def listUpdate(l1,index,value):
    if index <= len(l1)-1:
        l1[index]=value
        return 1
    else:
        return -1
   # return l1[index]
def main():
    list1=[10,40,23,21,67]
    i=5
    v1=43
    v2=(listUpdate(list1,i,v1))
    if v2==1:
        print(list1)
    else:
        print("Entered Index doesn't exist")
if __name__=='__main__':
    main()