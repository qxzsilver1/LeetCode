class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        first = {}
        count = {}
        degree = 0
        res = 0

        for i, x in enumerate(nums):
            if x not in first:
                first[x] = i
            count[x] = count.get(x, 0) + 1
            length = i - first[x] + 1

            if count[x] > degree:
                degree = count[x]
                res = length
            elif count[x] == degree:
                res = min(res, length)

        return res
