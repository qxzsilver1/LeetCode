class Solution:
    def addOperators(self, num: str, target: int) -> list[str]:
        res = []
        n = len(num)

        def evaluate(expr):
            total, term, sign, op = 0, 0, 1, '+'
            i = 0
            while i < len(expr):
                j = i
                
                while j < len(expr) and expr[j].isdigit():
                    j += 1
                val = int(expr[i:j])
                
                if op == '*':
                    term *= val
                else:
                    total += sign * term
                    term = val
                    sign = 1 if op == '+' else -1
                
                if j < len(expr):
                    op = expr[j]
                i = j + 1
            return total + sign * term

        def backtrack(i, path):
            if i == n:
                if evaluate(path) == target:
                    res.append(path)
                return
            
            for j in range(i + 1, n + 1):
                if j > i + 1 and num[i] == '0':
                    break
                text = num[i:j]
                
                if i == 0:
                    backtrack(j, text)
                else:
                    backtrack(j, path + '+' + text)
                    backtrack(j, path + '-' + text)
                    backtrack(j, path + '*' + text)

        backtrack(0, '')
        
        return res
