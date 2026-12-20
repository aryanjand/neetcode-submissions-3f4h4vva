class Solution:
    def isPalindrome(self, s: str) -> bool:
        def is_alpha(char: str) -> bool:
            return ord("a") <= ord(char) <= ord("z") or ord("0") <= ord(char) <= ord("9")

        s = s.lower()
        left, right = 0, len(s) - 1

        while left < right:
            while left < right and not is_alpha(s[left]):
                left += 1
            while left < right and not is_alpha(s[right]):
                right -= 1

            if s[left] != s[right]:
                return False

            left += 1
            right -= 1

        return True
