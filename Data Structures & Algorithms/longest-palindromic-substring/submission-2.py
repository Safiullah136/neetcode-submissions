class Solution:
    def longestPalindrome(self, s: str) -> str:
        a, b = "", ""
        i = 0
        while i < len(s):
            n = i + 1
            while n < len(s) and s[n] == s[i]:
                n += 1
            
            next_i = n

            m = i - 1
            while m >= 0 and n < len(s) and s[m] == s[n]:
                m -= 1
                n += 1
            
            if len(b) < n-m-1:
                a, b = b, s[m+1:n]
            
            i = next_i
        return b

