class Solution:
    def shortestWordDistance(self, wordsDict: list[str], word1: str, word2: str) -> int:
        indices1, indices2 = [], []

        for i in range(len(wordsDict)):
            if wordsDict[i] == word1:
                indices1.append(i)
            
            if wordsDict[i] == word2:
                indices2.append(i)
        
        res = float('inf')

        for i in indices1:
            x = bisect_right(indices2, i)

            if x != len(indices2):
                res = min(res, indices2[x] - i)
            
            if x != 0 and indices2[x - 1] != i:
                res = min(res, i - indices2[x - 1])

        return res
