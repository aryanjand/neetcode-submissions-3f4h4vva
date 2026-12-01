import math


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)

        def eatingTimeForK(k: int):
            hours = 0
            for p in piles:
                hours += math.ceil(p / k)
            return hours

        while left < right:
            mid = left + (right - left) // 2
            hours = eatingTimeForK(mid)

            if hours <= h:
                k = mid
                right = mid
            else:
                left = mid + 1

        return left
