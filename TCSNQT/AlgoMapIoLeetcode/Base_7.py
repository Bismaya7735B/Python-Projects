class Solution:
    def convertToBase(self,num :int) -> str:
        original=num
        num=abs(num)
        s=''
        if num==0:
            return "0"
        while num!=0:
            s=str(num%7)+s
            num//=7
        if original <0:
            s="-"+s
        return s
sol1=Solution()
if __name__=="__main__":
    print(f"Ans={sol1.convertToBase(-7)}")
    print(f"Ans={sol1.convertToBase(100)}")

"""
Given an integer num, return a string of its base 7 representation.

 

Example 1:

Input: num = 100
Output: "202"
Example 2:

Input: num = -7
Output: "-10"
"""