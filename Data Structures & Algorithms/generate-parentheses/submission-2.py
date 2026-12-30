class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res, path = [], []
        open, close = 0, 0

        def backtrack(open, close):
            #valid solutions base case
            if open == n and close == n:
                res.append("".join(path))
                return

            #base case to avoid recuriosn depth limit BUT we never hit this due to first condition returning early
            if open > n or close > n:
                return

            #rule 1: we chose open parenthsis as a default if we can still add parenthesis when open < n or open and close are both equal so we have a current paired up path. always pop after each backtrack call to undo last search and explore again while keeping track of open or just do open + 1 in the recursive call
            if open < n or open == close:
                path.append("(")
                # open += 1
                backtrack(open + 1, close)
                path.pop()
                # open -= 1
            
            #rule 2 we choose closed parenthesis only when we have more open than closed because the first condition already checks the other path where we chose open paarenthesis again when open > close so this is the second child path to check in that current path. pop after recursive call to undo and backtrack and keep track of close as well
            if open > close:
                path.append(")")
                # close += 1
                backtrack(open, close + 1)
                path.pop()
                # close -= 1
            
        backtrack(open, close)
        return res
            

        