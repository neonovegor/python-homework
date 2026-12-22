class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not s:
            return True

        index = 0
        for character in t:
            if character == s[index]:
                index += 1
                if index == len(s):
                    return True

        return False
