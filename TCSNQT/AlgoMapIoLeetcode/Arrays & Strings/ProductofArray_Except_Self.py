import math as m
from typing import List


class Solution:
    def productExceptSelf1(self, nums: List[int]) -> List[int]:
        ans=[]

        for i in range(len(nums)):
            ans.append(m.prod(nums[:i])*m.prod(nums[i+1:]))


        return ans

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n

        # Calculate left products
        left_product = 1
        for i in range(n):
            result[i] = left_product
            left_product *= nums[i]

        # Calculate right products and multiply with left products
        right_product = 1
        for i in range(n - 1, -1, -1):
            result[i] *= right_product
            right_product *= nums[i]

        return result
sol=Solution()

if __name__=="__main__":
    print(f"{sol.productExceptSelf([-1,1,0,-3,3])}")
    print(f"{sol.productExceptSelf([1,2,3,4])}")