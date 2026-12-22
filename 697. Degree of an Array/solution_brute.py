class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        count = {}
        for x in nums:
            count[x] = count.get(x, 0) + 1

        degree = max(count.values())
        n = len(nums)
        res = n

        for val, c in count.items():
            if c != degree:
                continue
            left = 0
            while nums[left] != val:
                left += 1
            right = n - 1
            while nums[right] != val:
                right -= 1
            res = min(res, right - left + 1)

        return res
