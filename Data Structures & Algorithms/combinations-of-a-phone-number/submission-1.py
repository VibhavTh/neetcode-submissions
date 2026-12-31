class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        # 2 3 
        # abc def 
        # ad, ae, af, bd, be, bf, cd, ce, cf

        # 2 3 4
        # a b c  def ghi
        # adg, adh, adi, aeg, aeh, aei, afg, afh, afi
        # bdg, bdh, bdi, beg, beh, bei, bfg, bfh, bfi
        # cdg, cdh, cdi, ceg, ceh, cei, cfg, cfh, cfi

        #3^len(digits) + 1 combinations

        book = defaultdict(list)

        book = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz",
        }

        res = []
        curStr = []

        def backtrack(i, curStr):

            if len(curStr) == len(digits):
                res.append("".join(curStr))
                return
            
            for c in book[digits[i]]:
                curStr.append(c)
                backtrack(i + 1, curStr)
                curStr.pop()

        backtrack(0, curStr)

        if not digits:
            return []
        return res
        