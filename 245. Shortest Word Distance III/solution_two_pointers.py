class Solution:
    def shortestWordDistance(self, wordsDict: list[str], word1: str, word2: str) -> int:
        a = b = -1
        res = len(wordsDict)

        for i, w in enumerate(wordsDict):
            if word1 == word2:
                if w == word1:
                    if a >= 0:
                        res = min(res, i - a)
                    a = i
            else:
                if w == word1:
                    a = i
                
                if w == word2:
                    b = i
                
                if a >= 0 and b >= 0:
                    res = min(res, abs(a - b))
        
        return res
