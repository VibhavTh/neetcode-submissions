class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res, path = [], []
        open, close = 0, 0

        def backtrack(open, close):
            if open == n and close == n:
                res.append("".join(path))

            if open > n or close > n:
                return

            if open < n or open == close:
                path.append("(")
                open += 1
                backtrack(open, close)
                path.pop()
                open -= 1
            
            if open > close:
                path.append(")")
                close += 1
                backtrack(open, close)
                path.pop()
                close -= 1
            
        backtrack(open, close)
        return res
            

        