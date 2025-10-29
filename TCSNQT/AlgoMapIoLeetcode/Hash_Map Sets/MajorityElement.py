"""

Given an array nums of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.



Example 1:

Input: nums = [3,2,3]
Output: 3
Example 2:

Input: nums = [2,2,1,1,1,2,2]
Output: 2

"""
from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        a = -1
        c = 0
        i = 0
        while i < len(nums):
            if c == 0:
                a = nums[i]
                c = 1
            elif nums[i] == a:
                c += 1
            else:
                c -= 1
            i += 1
        return a
class Solution1:
    def majorityElement(self,nums: List[int]) -> int:
        hashmap={key : 0 for key in nums}
        for n in nums:
            if n in hashmap:
                hashmap[n]+=1
        maxi=max(hashmap.values())
        for k,v in hashmap.items():
            if v==maxi:
                return k
sol1=Solution()
sol2=Solution1()
if __name__=="__main__":
    #print(f"Majority Element is {sol1.majorityElement([2,2,1,1,1,2,2,2])}")
    print(f"Majority Element is {sol2.majorityElement([2,2,1,1,1,2,2,2])}")