class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        count = [0] * 26
        diff = 0
        for a, b in zip(s1, s2):
            count[ord(a) - ord("a")] += 1
            count[ord(b) - ord("a")] -= 1
            if a != b:
                diff += 1

        if diff != 0 and diff != 2:
            return False
        
        for c in count:
            if c != 0:
                return False
        
        return True
