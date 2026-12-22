class Solution:
    def maximumGap(self, nums: List[int]) -> int:
        n = len(nums)
        
        if n < 2:
            return 0

        lo, hi = min(nums), max(nums)
        
        if lo == hi:
            return 0

        size = max(1, (hi - lo) // (n - 1))
        count = (hi - lo) // size + 1
        bucket_min = [-1] * count
        bucket_max = [-1] * count

        for x in nums:
            b = (x - lo) // size
            
            if bucket_min[b] == -1:
                bucket_min[b] = bucket_max[b] = x
            else:
                bucket_min[b] = min(bucket_min[b], x)
                bucket_max[b] = max(bucket_max[b], x)

        res = 0
        prev = lo
        
        for b in range(count):
            if bucket_min[b] == -1:
                continue
            res = max(res, bucket_min[b] - prev)
            prev = bucket_max[b]
        
        return res
