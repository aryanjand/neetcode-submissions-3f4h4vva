class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        nums = [n * -1 if n < 0 else n for n in nums]
        index = nums.index(min(nums))
        left, right = index - 1, index + 1
        res = [nums[index] ** 2]

        while 0 <= left and right < len(nums):
            if nums[left] < nums[right]:
                res.append(nums[left] ** 2)
                left -= 1
            else:
                res.append(nums[right] ** 2)
                right += 1
        while 0 <= left:
            res.append(nums[left] ** 2)
            left -= 1
        while right < len(nums):
            res.append(nums[right] ** 2)
            right += 1

        return res
