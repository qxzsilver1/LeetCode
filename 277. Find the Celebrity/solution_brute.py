# The knows API is already defined for you.
# return a bool, whether a knows b
# def knows(a: int, b: int) -> bool:

class Solution:
    def findCelebrity(self, n: int) -> int:
        def isCelebrity(i):
            for j in range(n):
                if i == j:
                    continue # don't ask if they know themselves
                if knows(i, j) or not knows(j, i):
                    return False
            
            return True

        for i in range(n):
            if isCelebrity(i):
                return i
        
        return -1
