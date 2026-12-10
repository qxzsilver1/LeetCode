class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        res = 0

        cnt = defaultdict(int)
        curr_sum = 0

        l = 0
        for r in range(len(nums)):
            curr_sum += nums[r]
            cnt[nums[r]] += 1

            if r - l + 1 > k:
                cnt[nums[l]] -= 1

                if cnt[nums[l]] == 0:
                    cnt.pop(nums[l])
                curr_sum -= nums[l]
                l += 1

            if len(cnt) == r - l + 1 == k:
                res = max(res, curr_sum)
        
        return res
