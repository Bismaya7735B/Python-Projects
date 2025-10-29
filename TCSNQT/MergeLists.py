class Solution:
    def mergeList(self,l1,l2):
        ans=[]
        i,j=0,0
        len1,len2=(len(l1),len(l2))

        while i<len1 and j<len2:
            ans.append(l1[i])
            ans.append(l2[j])
            i+=1
            j+=1

        ans.extend(l1[i:])
        ans.extend(l2[j:])

        return ans

sol=Solution()

if __name__=="__main__":
    print(sol.mergeList([23,45,1,2],[4,8,0]))

