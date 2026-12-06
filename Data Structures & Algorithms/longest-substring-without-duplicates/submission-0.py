class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freq = set()
        longest = 0

        l, r = 0, 0

        for r in range(len(s)):
            while l <= r and s[r] in freq:
                freq.remove(s[l])
                l += 1
            freq.add(s[r])
            longest = max(longest, r - l + 1)

        
        return longest


        