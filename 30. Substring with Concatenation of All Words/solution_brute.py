class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        word_len = len(words[0])
        m = len(words)
        need = Counter(words)
        res = []

        for i in range(len(s) - m * word_len + 1):
            seen = defaultdict(int)
            j = 0
            while j < m:
                piece = s[i + j * word_len : i + (j + 1) * word_len]
                if piece not in need or seen[piece] + 1 > need[piece]:
                    break
                seen[piece] += 1
                j += 1
            if j == m:
                res.append(i)

        return res
