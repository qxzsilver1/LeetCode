class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        seen = set()
        res = 0
        n = len(s)

        def backtrack(start: int) -> None:
            nonlocal res
            
            if len(seen) + (n - start) <= res:
                return
            
            if start == n:
                res = max(res, len(seen))
                return
            
            for end in range(start + 1, n + 1):
                sub = s[start:end]
                
                if sub not in seen:
                    seen.add(sub)
                    backtrack(end)
                    seen.remove(sub)

        backtrack(0)
        return res
