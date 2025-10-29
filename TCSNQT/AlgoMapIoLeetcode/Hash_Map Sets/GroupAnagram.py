from collections import defaultdict
from typing import List

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count_s = {}
        count_t = {}
        for ch in s:
            count_s[ch] = count_s.get(ch, 0) + 1
        for ch in t:
            count_t[ch] = count_t.get(ch, 0) + 1
        return count_s == count_t

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result= []
        n=len(strs)

        for i in range(n):
            anagrams=[strs[i]]
            for j in range(i+1,n):
                if self.isAnagram(strs[i],strs[j]):
                    anagrams.append(strs[j])
            result.append(anagrams)

        return result

    def groupAnagrams1(self, strs):
        temp = defaultdict(list)
        for word in strs:
            sorted_word = ''.join(sorted(word))
            temp[sorted_word].append(word)
        return list(temp.values())


class Solution1:
    def groupAnagrams(self,strs):
        result={}

        for word in strs:
            sorted_word="".join(sorted(word))
            if sorted_word not in result:
                result[sorted_word]=[]
            result[sorted_word].append(word)
        return list(result.values())

sol = Solution()
sol1=Solution1()
if __name__ == "__main__":

    print(sol1.groupAnagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']))
    print(sol.groupAnagrams1(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']))
    # print(sol.groupAnagrams1([""]))
    # print(sol.groupAnagrams1(["a"]))
"""
Given an array of strings strs, group the anagrams together. You can return the answer in any order.

An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.

 

Example 1:

Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
Example 2:

Input: strs = [""]
Output: [[""]]
Example 3:

Input: strs = ["a"]
Output: [["a"]]
"""