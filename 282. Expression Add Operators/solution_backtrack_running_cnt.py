class Solution:
    def addOperators(self, num: str, target: int) -> list[str]:
        res = []
        n = len(num)

        def backtrack(i, path, value, last):
            if i == n:
                if value == target:
                    res.append(path)
                return
            
            for j in range(i + 1, n + 1):
                if j > i + 1 and num[i] == '0':
                    break
                
                text = num[i:j]
                cur = int(text)
                
                if i == 0:
                    backtrack(j, text, cur, cur)
                else:
                    backtrack(j, path + '+' + text, value + cur, cur)
                    backtrack(j, path + '-' + text, value - cur, -cur)
                    backtrack(j, path + '*' + text, value - last + last * cur, last * cur)

        backtrack(0, '', 0, 0)
        
        return res
