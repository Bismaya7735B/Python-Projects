class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        i, j = 0, 0

        while i < len(haystack):
            while j < len(needle):
                if haystack[i] == needle[j]:
                    i += 1
                    j += 1
                    if j == len(needle):
                        return i - j
                else:
                    i = i - j + 1
                    j = 0
        if i == len(haystack):
            return -1

    def firstOccurrence(self, haystack: str, needle: str) -> int:
        if not needle:
            return 0

        i = 0
        while i < len(haystack):
            j = 0
            k = i
            while k < len(haystack):
                if haystack[k] == needle[j]:
                    j += 1
                else:
                    break
                if j == len(needle):
                    return i
                k += 1
            i += 1

        return -1

sol=Solution()
if __name__=="__main__":
    haystack="sadbutsad"
    needle="sad"
    print(sol.strStr(haystack,needle))
    print(sol.firstOccurrence(haystack,needle))