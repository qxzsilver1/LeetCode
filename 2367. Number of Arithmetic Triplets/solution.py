class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
        res = 0
        seen = set(nums)

        for num in nums:
            if num - diff in seen and num - 2 * diff in seen:
                res += 1
            
        return res
