class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        zero = [0]
        one = [0]

        for num in nums:
            node = 0
            
            for bit in range(30, -1, -1):
                children = one if (num >> bit) & 1 else zero
                
                if children[node] == 0:
                    zero.append(0)
                    one.append(0)
                    children[node] = len(zero) - 1
                node = children[node]

        res = 0
        
        for num in nums:
            node = 0
            cur = 0
            
            for bit in range(30, -1, -1):
                b = (num >> bit) & 1
                opposite = zero if b else one
                same = one if b else zero
                
                if opposite[node] != 0:
                    cur |= 1 << bit
                    node = opposite[node]
                else:
                    node = same[node]
            res = max(res, cur)

        return res
