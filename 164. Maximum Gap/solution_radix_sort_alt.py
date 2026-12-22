class Solution:
    def maximumGap(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 2:
            return 0

        arr = nums[:]
        
        for shift in range(0, 32, 8):
            count = [0] * 256
            
            for x in arr:
                count[(x >> shift) & 255] += 1
            
            for d in range(1, 256):
                count[d] += count[d - 1]

            out = [0] * n
            
            for x in reversed(arr):
                d = (x >> shift) & 255
                count[d] -= 1
                out[count[d]] = x
            arr = out

        res = 0
        
        for i in range(1, n):
            res = max(res, arr[i] - arr[i - 1])
        
        return res
