class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        res = []
        
        for i in range(len(nums) - k + 1):
            tmp = nums[i:i + k][:]
            tmp.sort()
            if k & 1:
                res.append(tmp[k // 2])
            else:
                res.append((tmp[k // 2] + tmp[(k - 1) // 2]) / 2)
        return res
