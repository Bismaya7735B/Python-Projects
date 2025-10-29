def longestConsecutive(nums):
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

# Example usage:
nums = [100, 4, 200, 1, 3, 2]
print(longestConsecutive(nums))
