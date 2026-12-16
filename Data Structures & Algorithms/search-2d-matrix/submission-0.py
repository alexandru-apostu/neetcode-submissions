class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        for r in matrix:
            left, right = 0, len(r) - 1
            while left <= right:
                middle = left + (right - left) // 2
                if target > r[middle]: 
                    left = middle + 1
                elif target < r[middle]:
                    right = middle - 1
                else:
                    return True
        return False
