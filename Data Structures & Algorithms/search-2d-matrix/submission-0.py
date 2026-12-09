class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        l, r = 0, m * n - 1
        while l <= r:
            mid = l + (r - l) // 2
            row, col = mid // n, mid % n
            midNum = matrix[row][col] 
            if midNum  > target:
                r = mid - 1
            elif midNum < target:
                l = mid + 1
            else:
                return True
        
        return False