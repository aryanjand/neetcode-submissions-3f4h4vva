class Solution:
    def validPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:
            if s[left] != s[right]:
                skipLeft = s[left + 1 : right + 1]
                skipRight = s[left:right]
                return skipLeft == skipLeft[::-1] or skipRight == skipRight[::-1]
            left, right = left + 1, right - 1
        return True

    def isAlphaNum(self, c):
        return (
            ord("A") <= ord(c) <= ord("Z")
            or ord("a") <= ord(c) <= ord("z")
            or ord("0") <= ord(c) <= ord("9")
        )
