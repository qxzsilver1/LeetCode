class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        words = set(wordList)
        if endWord not in words:
            return []

        parents = defaultdict(list)
        layer = {beginWord}
        found = False
        
        while layer and not found:
            words -= layer
            nextLayer = set()
            for word in layer:
                for i in range(len(word)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        nei = word[:i] + c + word[i + 1:]
                        if nei in words:
                            if nei == endWord:
                                found = True
                            nextLayer.add(nei)
                            parents[nei].append(word)
            layer = nextLayer

        if not found:
            return []

        res = []
        path = [endWord]

        def backtrack(word):
            if word == beginWord:
                res.append(path[::-1])
                return
            for parent in parents[word]:
                path.append(parent)
                backtrack(parent)
                path.pop()

        backtrack(endWord)
        
        return res
