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

sol=Solution()

if __name__=="__main__":
    s1,s2="moon","mono"
    result=sol.isAnagram(s1,s2)
    if result:
        print(f"{s1} and {s2} are anagram")
    else:
        print(f"{s1} and {s2} are not anagram")