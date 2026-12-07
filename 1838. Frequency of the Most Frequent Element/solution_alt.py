class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        nums.sort()
        l = 0
        curr = 0

        for r in range(len(nums)):
            target = nums[r]
            curr += target

            if (r - l + 1) * target - curr > k:
                curr -= nums[l]
                l += 1
        
        return len(nums) - l
