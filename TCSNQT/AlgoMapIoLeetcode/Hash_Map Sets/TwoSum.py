class Solution:
    def twoSum(self,nums,target):

        ans={}

        for i,n in enumerate(nums):
            c=target-n

            if c in ans:
                return [ans[c],i]
            ans[n]=i
        return []

    def twoSum1(self,nums,target):

        ans={}

        for i in range(len(nums)):
            ans[nums[i]]=i

        for i in range(len(nums)):
            y=target-nums[i]

            if y in ans and ans[y]!=i:
                return [ans[y],i]
        return []
sol=Solution()

if __name__=="__main__":
    print(f"{sol.twoSum([2,3,4,7],9)}")
    print(f"{sol.twoSum1([2,3,4,7],9)}")