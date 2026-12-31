class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res = []
        path = []

        def isPalindrome(s, i, j):
            while i <= j:
                if s[i] != s[j]:
                    return False
                
                i += 1
                j -= 1
            
            return True


        def backtrack(start): 
            if start == len(s):
                res.append(path[:])
                return
            
            for end in range(start, len(s)):
                if isPalindrome(s, start, end):
                    path.append(s[start:end + 1])
                    backtrack(end + 1)
                    path.pop()


        backtrack(0)

        return res



        