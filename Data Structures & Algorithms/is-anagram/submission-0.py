class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        result = {}
        num1 = len(s)
        num2 = len(t)
        if num1!=num2:
            return False

        s = sorted(s)
        t = sorted(t)

        for i in range(num1):
            if s[i]!=t[i]:
                return False

        return True
        