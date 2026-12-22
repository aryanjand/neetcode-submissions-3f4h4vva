class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        numsMap = {}
        res = []

        for key, value in nums1:
            numsMap[key] = numsMap.get(key, 0) + value
        for key, value in nums2:
            numsMap[key] = numsMap.get(key, 0) + value
        for key, value in sorted(numsMap.items()):
            res.append([key, value])

        return res