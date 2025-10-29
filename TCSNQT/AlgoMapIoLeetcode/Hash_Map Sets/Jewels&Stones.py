class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        c = 0
        for i in stones:
            if i in jewels:
                c += 1
        return c


class Solution1:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        hashmap = {key: 0 for key in jewels}
        for st in stones:
            if st in hashmap:
                hashmap[st] += 1

        return sum(hashmap.values()),hashmap



sol1=Solution1()

if __name__=="__main__":
    print(f"{sol1.numJewelsInStones("aA","aAAbbbb")}")



"""

You're given strings jewels representing the types of stones that are jewels, and stones representing the stones you have. Each character in stones is a type of stone you have. You want to know how many of the stones you have are also jewels.

Letters are case sensitive, so "a" is considered a different type of stone from "A".

 

Example 1:

Input: jewels = "aA", stones = "aAAbbbb"
Output: 3
Example 2:

Input: jewels = "z", stones = "ZZ"
Output: 0

"""