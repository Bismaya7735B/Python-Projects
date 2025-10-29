from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        count = set()
        for ch in nums:
            if ch in count:
                return True
            count.add(ch)

        return False

    def containsDuplicate1(self, nums: List[int]) -> bool:
        count = {}
        for ch in nums:
            count[ch] = count.get(ch, 0) + 1
        maxx = max(count.values())
        if maxx >= 2:
            return True
        return False


def contains_duplicate(nums: List[int]) -> bool:
    sorted_nums = sorted(nums)

    new_nums = sorted(set(nums))
    if sorted_nums != new_nums:
        return True
    return False

if __name__=="__main__":
    print(contains_duplicate([1,2,3,2,1]))