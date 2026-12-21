class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = "".join([c for c in s if c.isalnum()])
        if new_s.lower() == new_s[::-1].lower():
            return True
        else:
            return False

        