class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # one-pass method: use 3 hash sets for rows, columns, squares
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set) # store key as tuple (row // 3, col // 3) 

        # loop through each element and check validity each time
        for row in range(9):
            for col in range(9):
                # move on if element is not populated 
                if board[row][col] == ".":
                    continue
                # check invalidity of element
                if (
                    board[row][col] in rows[row] or
                    board[row][col] in cols[col] or
                    board[row][col] in squares[(row // 3, col // 3)]
                ):
                    return False
                # add element to seen elements in all hash sets
                rows[row].add(board[row][col])
                cols[col].add(board[row][col])
                squares[(row // 3, col // 3)].add(board[row][col])

        return True