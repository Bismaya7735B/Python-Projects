from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest_length = 0
        explored_map = {}

        for num in nums:
            explored_map[num] = False

        for num in nums:
            curr_length = 1

            next_num = num + 1
            while next_num in explored_map and not explored_map[next_num]:
                curr_length += 1
                explored_map[next_num] = True
                next_num += 1

            prev_num = num - 1
            while prev_num in explored_map and not explored_map[prev_num]:
                curr_length += 1
                explored_map[prev_num] = True
                prev_num -= 1

            longest_length = max(longest_length, curr_length)

        return longest_length

    def longestConsecutive1(self, nums):
        nums_set = set(nums)  # Convert the list to a set for faster lookups
        longest_length = 0

        for num in nums:
            if num - 1 not in nums_set:  # Check if num is the start of a sequence
                current_length = 1
                while num + 1 in nums_set:
                    num += 1
                    current_length += 1
                longest_length = max(longest_length, current_length)

        return longest_length
    def find_sequences(self, nums):
        nums_set = set(nums)  # Convert the list to a set for faster lookups
        sequences = []

        for num in nums:
            if num + 1  in nums_set:  # Check if num is the start of a sequence
                current_sequence = [num]
                while num + 1 in nums_set:
                    num += 1
                    current_sequence.append(num)
                sequences.append(current_sequence)

        return sequences

sol=Solution()

if __name__=="__main__":
    print(f"{sol.find_sequences([100,4,101,1,2,3])}")
    print(f"{sol.longestConsecutive1([100,4,101,1,2,3])}")
    print(f"{sol.longestConsecutive1([0,1,9,6,5,-1])}")
    print(f"{sol.find_sequences([0,1,9,6,5,-1])}")
