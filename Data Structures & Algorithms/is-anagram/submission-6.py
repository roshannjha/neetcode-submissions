class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        p = len(s)
        k = len(t)
        co = 0

        if p!=k:
            return False

        if sorted(s) == sorted(t):
            return True

        else:
            return False


        