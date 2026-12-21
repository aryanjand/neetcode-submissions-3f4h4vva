class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i = 0
        for j, num in enumerate(nums):
            nums[i], nums[j] = nums[j], nums[i]
            if num != 0:
                i += 1
