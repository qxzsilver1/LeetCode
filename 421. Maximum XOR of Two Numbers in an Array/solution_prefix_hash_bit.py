class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        res = mask = 0
        
        for bit in range(30, -1, -1):
            mask |= 1 << bit
            prefixes = {num & mask for num in nums}
            candidate = res | (1 << bit)
            
            if any((candidate ^ prefix) in prefixes for prefix in prefixes):
                res = candidate
        return res
