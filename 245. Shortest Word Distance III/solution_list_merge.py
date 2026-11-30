class Solution:
    def shortestWordDistance(self, wordsDict: list[str], word1: str, word2: str) -> int:
        indices = list()

        for i in range(len(wordsDict)):
            if wordsDict[i] == word1:
                indices.append((i, 0))
            
            if wordsDict[i] == word2:
                indices.append((i, 1))
        
        res = float('inf')

        for i in range(len(indices) - 1):
            if indices[i][1] != indices[i + 1][1] and indices[i][0] != indices[i + 1][0]:
                res = min(res, indices[i + 1][0] - indices[i][0])

        return res
