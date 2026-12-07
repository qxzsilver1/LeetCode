class Solution:
    def isZeroArray(self, nums: List[int], queries: List[List[int]]) -> bool:
        delta_array = [0] * (len(nums) + 1)

        for l, r in queries:
            delta_array[l] += 1
            delta_array[r + 1] -= 1
        
        operations_cnt = []
        curr_ops = 0

        for delta in delta_array:
            curr_ops += delta
            operations_cnt.append(curr_ops)
        
        for ops, target in zip(operations_cnt, nums):
            if ops < target:
                return False
        
        return True
