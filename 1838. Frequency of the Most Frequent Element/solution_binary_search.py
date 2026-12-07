class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        nums.sort()
        prefix = [nums[0]]

        for i in range(1, len(nums)):
            prefix.append(nums[i] + prefix[-1])
        
        res = 0

        def check(i):
            target = nums[i]
            l, r = 0, i
            best = i

            while l <= r:
                m = (l + r) // 2
                cnt = i - m + 1
                final_sum = cnt * target

                orig_sum = prefix[i] - prefix[m] + nums[m]
                operations_needed = final_sum - orig_sum

                if operations_needed > k:
                    l = m + 1
                else:
                    best = m
                    r = m - 1
            
            return i - best + 1
        
        for i in range(len(nums)):
            res = max(res, check(i))
        
        return res
