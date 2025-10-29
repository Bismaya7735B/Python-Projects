"""
You are given an n x n 2D matrix representing an image, rotate the image by 90 degrees (clockwise).

You have to rotate the image in-place, which means you have to modify the input 2D matrix directly. DO NOT allocate another 2D matrix and do the rotation.

Input: matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
Output: [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]

"""
from typing import List


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        print(f"Matrix Before Roatation:{matrix}")
        for i in range(0, (n + 1) // 2):
            for j in range(n // 2):
                #4 way Swaps
                #temp=bottom left
                temp = matrix[n - 1 - j][i]

                #bottom left=bottom right
                matrix[n - 1 - j][i] = matrix[n - 1 - i][n - j - 1]

                #bottom right = top right
                matrix[n - 1 - i][n - j - 1] = matrix[j][n - 1 - i]

                #top rigth = top left
                matrix[j][n - 1 - i] = matrix[i][j]

                #top left=temp
                matrix[i][j] = temp
        print(f"Matrix After Roatation:{matrix}")

sol=Solution()
if __name__=="__main__":
    sol.rotate([[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]])
