alphanumeric = "abcdefghijklmnopqrstuvwxyz0123456789"

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = "".join(char for char in s if char in alphanumeric)
        for i in range((len(s) + 1) // 2 ):
            if s[i] != s[len(s) - i - 1]:
                return False

        return True