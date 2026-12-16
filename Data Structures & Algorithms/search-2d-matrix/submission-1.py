class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for x in range(len(matrix)):
            for j in range(len(matrix[x])):
                if matrix[x][j] == target:  # Swapped j and x
                    return True
        return False
