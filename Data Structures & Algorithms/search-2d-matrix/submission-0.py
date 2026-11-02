class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        
        ROWS = len(matrix)
        COLS = len(matrix[0])

        low = 0
        high = ROWS * COLS
        while low < high:
            m = low + (high - low) // 2

            row = m // COLS
            col = m % COLS

            if target > matrix[row][col]:
                low = m + 1
            elif target < matrix[row][col]:
                high = m 
            else:
                return True
        return False

                