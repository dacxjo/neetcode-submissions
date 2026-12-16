class Solution:
    def isPalindrome(self, s):
        return s == s[::-1]\

    def longestPalindrome(self, s: str) -> str:
        l = 0
        longest = ""
        while l <= len(s) - 1:
            for r in range(l,len(s)):
                curr = s[l:r+1]
                if self.isPalindrome(curr):
                    if len(curr) > len(longest):                  
                        longest = curr
            l += 1
        return longest
