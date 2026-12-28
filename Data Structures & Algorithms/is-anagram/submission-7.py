class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sLen, tLen = len(s), len(t)
        if sLen != tLen:
            return False

        sCount = [0] * 26
        tCount = [0] * 26

        for sChar, tChar in zip(s, t):
            sCount[ord(sChar) - ord("a")] += 1
            tCount[ord(tChar) - ord("a")] += 1
        
        return sCount == tCount
