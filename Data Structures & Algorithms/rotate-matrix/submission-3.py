class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # reverse -> transpose = 90 degree clockwise rotation trick
        # reverse is flip matrix vertically, transpose is flip diagonally (top left to bottom right is diagonal)

        # reverse matrix vertically (row order reverses)
        matrix.reverse()

        # transpose matrix
        for i in range(len(matrix)): # for each row
            for j in range(i + 1, len(matrix)): # for each column to the right of the main diagonal (upper-right triangle)
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

