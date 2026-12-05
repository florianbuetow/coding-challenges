# link: https://leetcode.com/problems/resulting-string-after-adjacent-removals/

class Solution:
    def resultingString(self, s: str) -> str:
        # O(n) time and space
        result = []
        for c in s:     
            flag = False
            if result:                
                flag |= ord(result[-1]) % 26 == (ord(c) + 1) % 26 
                flag |= (ord(result[-1]) + 1) % 26  == ord(c) % 26 
            if flag:
                result.pop()
            else:
                result.append(c)
        return ''.join(result)
