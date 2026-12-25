class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first_mx, second_mx, third_mx = -inf, -inf, -inf

        for num in nums:
            if first_mx == num or second_mx == num or third_mx == num:
                continue
            
            if first_mx <= num:
                third_mx = second_mx
                second_mx = first_mx
                first_mx = num
            elif second_mx <= num:
                third_mx = second_mx
                second_mx = num
            elif third_mx <= num:
                third_mx = num
        
        if third_mx == -inf:
            return first_mx
        
        return third_mx
