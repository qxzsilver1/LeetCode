class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        perm = [str(i) for i in range(1, n + 1)]
        
        for _ in range(k - 1):
            i = n - 2
            
            while perm[i] >= perm[i + 1]:
                i -= 1
            j = n - 1
            
            while perm[j] <= perm[i]:
                j -= 1
            perm[i], perm[j] = perm[j], perm[i]
            perm[i + 1:] = reversed(perm[i + 1:])
        
        return "".join(perm)
