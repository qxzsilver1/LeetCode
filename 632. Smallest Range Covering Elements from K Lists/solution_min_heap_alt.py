class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        min_heap = []
        curr_max = nums[0][0]
        curr_min = nums[0][0]

        for i, row in enumerate(nums):
            val = row[0]
            heapq.heappush(min_heap, (val, i, 0))
            if val > curr_max:
                curr_max = val
            if val < curr_min:
                curr_min = val

        bestL, bestR = curr_min, curr_max

        while True:
            val, listIdx, elemIdx = heapq.heappop(min_heap)
            if curr_max - val < bestR - bestL or (
                curr_max - val == bestR - bestL and val < bestL
            ):
                bestL, bestR = val, curr_max

            if elemIdx + 1 == len(nums[listIdx]):
                break

            nextVal = nums[listIdx][elemIdx + 1]
            heapq.heappush(min_heap, (nextVal, listIdx, elemIdx + 1))
            
            if nextVal > curr_max:
                curr_max = nextVal

        return [bestL, bestR]
