class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        small, large = SortedList(), SortedList()
        res = []
        
        for i in range(len(nums)):
            if len(small) == 0 or nums[i] <= small[-1]:
                small.add(nums[i])
            else:
                large.add(nums[i])
            if i >= k:
                if nums[i - k] in small:
                    small.remove(nums[i - k])
                else:
                    large.remove(nums[i - k])
            if len(small) > len(large) + 1:
                large.add(small.pop())
            if len(large) > len(small):
                small.add(large.pop(0))
            if i >= k - 1:
                res.append(small[-1] if k & 1 else (small[-1] + large[0]) / 2)
        return res
