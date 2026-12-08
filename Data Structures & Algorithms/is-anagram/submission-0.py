class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False

        seen_count = {}
        for c in s:
            seen_count[c] = seen_count.get(c, 0) + 1 

        for c in t:
            if c not in seen_count:
                return False
            seen_count[c] -= 1
            if seen_count[c] <0:
                return False
        return True
            

        

        
