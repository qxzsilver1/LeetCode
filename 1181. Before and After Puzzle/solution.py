class Solution:
    def beforeAndAfterPuzzles(self, phrases: list[str]) -> list[str]:
        words = [phrase.split() for phrase in phrases]
        res = set()

        for i, first in enumerate(words):
            for j, second in enumerate(words):
                if i != j and first[-1] == second[0]:
                    res.add(' '.join(first + second[1:]))
        
        return sorted(res)
