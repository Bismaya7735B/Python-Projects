from itertools import product
class Solution:
    def isSubsequence(self, s: str, s1: str) -> bool:
        i, j = 0, 0
        while i < len(s) and j < len(s1):
            if s[i] == s1[j]:
                i += 1
                j += 1
            else:
                j += 1
        if i == len(s):
            return True
        return False


solution=Solution()
if __name__=="__main__":
    print(solution.isSubsequence("abc","baab"))
    print(solution.isSubsequence("abc","ahbgdc"))

"""
A subsequence of a string is a new string that is formed from the original string by deleting some (can be none) of 
the characters without disturbing the relative positions of the remaining characters. 
(i.e., "ace" is a subsequence of "abcde" while "aec" is not).

 

Example 1:

Input: s = "abc", t = "ahbgdc"
Output: true
Example 2:

Input: s = "axc", t = "ahbgdc"
Output: false
"""