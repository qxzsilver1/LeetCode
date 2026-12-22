class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        words = set(wordList)
        if endWord not in words:
            return []
        words.discard(beginWord)

        res = []
        layer = [[beginWord]]
        while layer and not res:
            used = set()
            nextLayer = []
            for path in layer:
                word = path[-1]
                for i in range(len(word)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        nei = word[:i] + c + word[i + 1:]
                        if nei in words:
                            used.add(nei)
                            newPath = path + [nei]
                            nextLayer.append(newPath)
                            if nei == endWord:
                                res.append(newPath)
            words -= used
            layer = nextLayer

        return res
