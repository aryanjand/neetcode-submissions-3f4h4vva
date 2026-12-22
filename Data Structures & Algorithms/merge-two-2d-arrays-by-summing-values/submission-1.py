class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        n, m = len(nums1), len(nums2)
        i = j = 0
        res = []

        while i < n and j < m:
            k1, v1 = nums1[i]
            k2, v2 = nums2[j]
            if k1 < k2:
                res.append([k1, v1])
                i += 1
            elif k1 > k2:
                res.append([k2, v2])
                j += 1
            else:
                res.append([k1, v1 + v2])
                i, j = i + 1, j + 1
        
        while i < n:
            k1, v1 = nums1[i]
            res.append([k1, v1])
            i += 1
        while j < m:
            k2, v2 = nums2[j]
            res.append([k2, v2])
            j += 1

        return res
