class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        h = Counter(secret)

        bulls, cows = 0, 0

        for i, c in enumerate(guess):
            if c in h:
                if c == secret[i]:
                    bulls += 1
                    cows -= int(h[c] <= 0)
                else:
                    cows += int(h[c] > 0)
                
                h[c] -= 1
        
        return '{}A{}B'.format(bulls, cows)
