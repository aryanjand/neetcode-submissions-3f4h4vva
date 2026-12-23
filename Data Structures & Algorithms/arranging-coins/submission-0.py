class Solution:
    def arrangeCoins(self, n: int) -> int:
        left, right = 1, n

        while left <= right:
            mid = left + (right - left) // 2
            coins = mid * (mid + 1) // 2

            if coins > n:
                right = mid - 1
            elif coins < n:
                left = mid + 1
            else:
                return mid

        return left - 1
