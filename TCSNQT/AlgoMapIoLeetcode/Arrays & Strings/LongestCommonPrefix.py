from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_len = float('inf')

        for s in strs:
            if len(s) < min_len:
                min_len = len(s)

        i = 0
        while i < min_len:
            for s in strs:
                if s[i] != strs[0][i]:
                    return s[:i]

            i += 1
        return s[:i]

sol=Solution()

if __name__=="__main__":
    print(f"Longest Common Prefix is {sol.longestCommonPrefix(["flower","flow","flight"])}")
    print(f"Longest Common Prefix is {sol.longestCommonPrefix(["dog","racecar","car"])}")
