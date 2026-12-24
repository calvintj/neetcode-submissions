class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countS = {}
        countT= {}

        for letter in s:
            if letter not in countS:
                countS[letter] = 1
            else:
                countS[letter] += 1

        for letter in t:
            if letter not in countT:
                countT[letter] = 1
            else:
                countT[letter] += 1
        
        return countS == countT