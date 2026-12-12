class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_val_in_range = 10 ** 5
        max1, max2 = 0, 0

        for x in nums:
            x = abs(x)

            if x > max1:
                max2 = max1
                max1 = x
            elif x > max2:
                max2 = x
        
        return max1 * max2 * max_val_in_range
