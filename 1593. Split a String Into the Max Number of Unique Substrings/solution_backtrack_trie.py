class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        class TrieNode:
            def __init__(self):
                self.children = {}
                self.used = False

        root = TrieNode()
        n = len(s)
        res = 0

        def backtrack(start: int, count: int) -> None:
            nonlocal res
            
            if count + (n - start) <= res:
                return
            
            if start == n:
                res = max(res, count)
                return
            node = root
            
            for end in range(start, n):
                c = s[end]
                
                if c not in node.children:
                    node.children[c] = TrieNode()
                node = node.children[c]
                
                if not node.used:
                    node.used = True
                    backtrack(end + 1, count + 1)
                    node.used = False

        backtrack(0, 0)
        return res
