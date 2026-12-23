class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # rotate one element by one element (starting with corners), outer to inner layer
        l, r = 0, len(matrix) - 1
        
        while l < r: # outer loop to iterate through outer -> inner layers of square matrix
            for i in range(r - l): # to handle element by element in same layer, notice we only need to handle n - 1 rotations
                top, bottom = l, r

                # save top left value
                top_left = matrix[top][l + i] # +i is to handle next element in the same layer's rotation

                # move bottom left into top left
                matrix[top][l + i] = matrix[bottom - i][l] # -i goes up for top/bottom

                # move bottom right into bottom left
                matrix[bottom - i][l] = matrix[bottom][r - i]

                # move top right into bottom right
                matrix[bottom][r - i] = matrix[top + i][r]

                # move top left into top right
                matrix[top + i][r] = top_left
            
            # increment/decrement pointers to work on next inner layer
            l += 1
            r -= 1

