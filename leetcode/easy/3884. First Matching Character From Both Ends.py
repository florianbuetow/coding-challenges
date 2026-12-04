# link: https://leetcode.com/problems/first-matching-character-from-both-ends/

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # O(n) time and O(1) space
        for i in range(len(s) // 2 + 1):
            if s[i] == s[-(i+1)]:
                return i
        return -1
