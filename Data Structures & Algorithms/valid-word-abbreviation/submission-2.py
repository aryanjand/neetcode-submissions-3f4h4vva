class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        n, m = len(word), len(abbr)
        i = j = 0
        digit = ""
        while i < n and j < m:
            if abbr[j].isdigit():
                if abbr[j] == "0":
                    return False
                while j < m and abbr[j].isdigit():
                    digit += abbr[j]
                    j += 1
                i += int(digit)
                digit = ""
            else:
                if word[i] != abbr[j]:
                    return False
                i, j = i + 1, j + 1
        
        return i == n and j == m