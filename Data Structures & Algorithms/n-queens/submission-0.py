class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        #we should know that the rule is there can only be one queen in each row and column like valid sudoku so we can use a row set and a column set to help check that ONLY ONE rule. We also need two diagonal sets as well since queens can move diagonally and we use the row and column indices to calculate the diagonal indice in the diagonal sets  

        cols = set()
        posDiag = set() # r + c
        negDiag = set() # r - c
        
        res = []
        board = [["."] * n for i in range(n)]

  
        def backtrack(r):
            if r == n:
                #we need
                res.append(["".join(row) for row in board]) 
                return
            
            for c in range(n):
                if c not in cols and (r + c) not in posDiag and (r - c) not in negDiag:
                    board[r][c] = "Q"
                    cols.add(c)
                    posDiag.add(r + c)
                    negDiag.add(r - c)
                    backtrack(r + 1)


                    board[r][c] = "."
                    cols.remove(c)
                    posDiag.remove(r + c)
                    negDiag.remove(r - c)
            
        backtrack(0)
        return res

                

        

        