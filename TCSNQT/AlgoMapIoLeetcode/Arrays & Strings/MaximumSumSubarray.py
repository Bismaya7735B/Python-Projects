class Solution:
    def maxSum(self,l):
        currmax=l[0]
        max_sofar=l[0]

        for i in range(1,len(l)):
            currmax=max(l[i],l[i]+currmax)
            max_sofar=max(currmax,max_sofar)
        return max_sofar

sol=Solution()

if __name__=="__main__":
    print(f"Maximum Sub Array Sum:{sol.maxSum([-2,-5,6,-2,-3,1,5,-6])}")