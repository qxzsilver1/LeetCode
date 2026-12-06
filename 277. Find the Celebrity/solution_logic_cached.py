# The knows API is already defined for you.
# return a bool, whether a knows b
# def knows(a: int, b: int) -> bool:

class Solution:

    @lru_cache(maxsize= None)
    def cachedKnows(self, a, b):
        return knows(a, b)
    
    def findCelebrity(self, n: int) -> int:
        def isCelebrity(i):
            for j in range(n):
                if i == j:
                    continue # don't ask if they know themselves
                if self.cachedKnows(i, j) or not self.cachedKnows(j, i):
                    return False
            
            return True

        candidate = 0
        
        for i in range(1, n):
            if self.cachedKnows(candidate, i):
                candidate = i
        
        if isCelebrity(candidate):
            return candidate
        
        return -1
