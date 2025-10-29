from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        leftProduct, rightProduct = 1, 1

        max_sofar = nums[0]

        for i in range(n):
            leftProduct = 1 if leftProduct == 0 else leftProduct
            rightProduct = 1 if rightProduct == 0 else rightProduct

            leftProduct *= nums[i]
            rightProduct *= nums[n - 1 - i]

            max_sofar = max(max_sofar, max(leftProduct, rightProduct))
        return max_sofar
sol=Solution()

if __name__=="__main__":
    print(sol.maxProduct([2,3,-2,4]))
