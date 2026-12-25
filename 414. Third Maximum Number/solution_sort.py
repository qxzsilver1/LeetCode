class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums.sort(reverse=True)

        element_cnt = 1
        prev_elem = nums[0]

        for i in range(len(nums)):
            if nums[i] != prev_elem:
                element_cnt += 1
                prev_elem = nums[i]
            
            if element_cnt == 3:
                return nums[i]
        
        return nums[0]
