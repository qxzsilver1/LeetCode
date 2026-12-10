class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos_mapping = { x: i for i, x in enumerate(nums) }

        for x, y in operations:
            idx = pos_mapping[x]
            nums[idx] = y
            pos_mapping.pop(x)
            pos_mapping[y] = idx
        
        return nums
