class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        min_heap = []
        taken = set()

        for i in range(len(nums)):
            if nums[i] in taken:
                continue
            
            if len(min_heap) == 3:
                if min_heap[0] < nums[i]:
                    taken.remove(heappop(min_heap))

                    heappush(min_heap, nums[i])
                    taken.add(nums[i])
            else:
                heappush(min_heap, nums[i])
                taken.add(nums[i])
        
        if len(min_heap) == 1:
            return min_heap[0]
        elif len(min_heap) == 2:
            first_num = heappop(min_heap)
            return max(first_num, min_heap[0])
        
        return min_heap[0]
