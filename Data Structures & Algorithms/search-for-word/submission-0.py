class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        def dfs(r, c, i):
            
            #base case when we find the answer
            if i == len(word):
                return True
            
            #check if we're out of bounds
            if r >= rows or r < 0 or c >= cols or c < 0:
                return False
        
            #check if current path is still valid
            if board[r][c] != word[i]:
                return False
            
            #mark the path to avoid reusing and "include"
            board[r][c] = "#"
            found = dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1)
            
            #restore the path
            board[r][c] = word[i]

            return found
        
        for row in range(rows):
            for col in range(cols):
                if dfs(row, col, 0):
                    return True
        
        return False
        
