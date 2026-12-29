class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])

        # validate rows
        for i in range(rows):
            seen = set()
            for j in range(cols):
                if board[i][j] == ".":
                    continue

                if board[i][j] in seen:
                    return False

                seen.add(board[i][j])
        
        # validate columns
        for i in range(rows):
            seen = set()
            for j in range(cols):
                if board[j][i] == ".":
                    continue

                if board[j][i] in seen:
                    return False

                seen.add(board[j][i])

        # validate sub-matrices
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                seen = set()
                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        if board[r][c] == ".":
                            continue

                        if board[r][c] in seen:
                            return False

                        seen.add(board[r][c])

        return True
               