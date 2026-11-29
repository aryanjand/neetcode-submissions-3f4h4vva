class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])

        top, bottom = 0, ROWS - 1  # ROWS
        row = 0

        while top <= bottom:
            mid = (top + bottom) // 2
            if matrix[mid][COLS - 1] < target:
                top = mid + 1
            elif matrix[mid][0] > target:
                bottom = mid - 1
            else:
                row = mid
                break

        if top > bottom:
            return False

        left, right = 0, COLS - 1  # COLS

        while left <= right:
            mid = (left + right) // 2
            if matrix[row][mid] < target:
                left = mid + 1
            elif matrix[row][mid] > target:
                right = mid - 1
            else:
                return True
        
        return False
