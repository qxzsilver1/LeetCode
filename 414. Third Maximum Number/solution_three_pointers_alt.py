class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first_mx, second_mx, third_mx = (-1, False), (-1, False), (-1, False)

        for num in nums:
            if (first_mx[1] and first_mx[0] == num) or (second_mx[1] and second_mx[0] == num) or (third_mx[1] and third_mx[0] == num):
                continue
            
            if not first_mx[1] or first_mx[0] <= num:
                third_mx = second_mx
                second_mx = first_mx
                first_mx = (num, True)
            elif not second_mx[1] or second_mx[0] <= num:
                third_mx = second_mx
                second_mx = (num, True)
            elif not third_mx[1] or third_mx[0] <= num:
                third_mx = (num, True)
        
        if not third_mx[1]:
            return first_mx[0]
        
        return third_mx[0]
