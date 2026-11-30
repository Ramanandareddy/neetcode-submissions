class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        mpr=defaultdict(set)
        mpc=defaultdict(set)
        mpg=defaultdict(set)
        for r in range(9):
            for c in range(9):
                if board[r][c]=='.':
                    continue
                if board[r][c] in mpr[r] or board[r][c] in mpc[c] or board[r][c] in mpg[(r//3,c//3)]:
                    return False
                mpr[r].add(board[r][c])
                mpc[c].add(board[r][c])
                mpg[(r//3,c//3)].add(board[r][c])
        return True
                