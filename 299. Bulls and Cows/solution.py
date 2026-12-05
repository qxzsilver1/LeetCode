class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        digits = [[0, 0, 0] for i in range(10)] # list of pairs (secret, guess, matches)
        
        n = len(secret)

        for i in range(n):
            if secret[i] == guess[i]:
                s = int(secret[i])
                digits[s][0] += 1
                digits[s][1] += 1
                digits[s][2] += 1
            else:
                s, g = int(secret[i]), int(guess[i])
                digits[s][0] += 1
                digits[g][1] += 1
        
        bulls = 0
        cows = 0

        for s, g, m in digits:
            bulls += m
            cows += min(s - m, g - m)
        
        return str(bulls) + 'A' + str(cows) + 'B'
