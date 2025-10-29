def mergeSortedList(l1,l2):
    new_List=[]
    merged_list=[]
    i,j=0,0
    while i<len(l1) and j<len(l2):
        if l1[i]<l2[j]:
            new_List.append(l1[i])
            i+=1
        else:
            new_List.append(l2[j])
            j+=1
    while i<len(l1):
        new_List.append(l1[i])
        i+=1
    while j<len(l2):
        new_List.append(l2[j])
        j+=1
    for i in new_List:
        if i not in merged_list:
            merged_list.append(i)
    return  (merged_list)
def main():

    print(f"{mergeSortedList([1,2,3,4],[3,4,5])}")
    print(f"{mergeSortedList([3,4,2,1],[6,9,7])}")
if __name__=="__main__":
    main()
