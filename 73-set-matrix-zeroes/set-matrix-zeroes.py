class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        rows=len(matrix)
        cols=len(matrix[0])

        row_tracker=[0]*rows
        col_tracker=[0]*cols

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j]==0:
                  row_tracker[i]=-1
                  col_tracker[j]=-1

        for i in range(rows):
            for j in range(cols):
                if row_tracker[i]==-1 or col_tracker[j]==-1:
                    matrix[i][j]=0        
        
        return matrix