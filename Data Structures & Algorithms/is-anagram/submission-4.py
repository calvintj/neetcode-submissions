def count_letters(word):
    count = {}
    for letter in word:
            if letter not in count:
                count[letter] = 1
            else:
                count[letter] += 1
    return count

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return count_letters(s) == count_letters(t)