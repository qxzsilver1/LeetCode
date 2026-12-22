class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnts = sorted(Counter(s).values(), reverse= True)

        return len(s) - sum(cnts[:k])
