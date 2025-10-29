from collections import Counter


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count = Counter(magazine)
        
        for ch in ransomNote:
            if ch not in count:
                return False
            elif count[ch] == 1:
                del count[ch]
            else:
                count[ch] -= 1
        return True
sol=Solution()

if __name__=="__main__":
    print(f"{sol.canConstruct("a","b")}")
    print(f"{sol.canConstruct("aa","ab")}")
    print(f"{sol.canConstruct("aa","aab")}")

"""
Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.

 

Example 1:

Input: ransomNote = "a", magazine = "b"
Output: false
Example 2:

Input: ransomNote = "aa", magazine = "ab"
Output: false
Example 3:

Input: ransomNote = "aa", magazine = "aab"
Output: true
"""