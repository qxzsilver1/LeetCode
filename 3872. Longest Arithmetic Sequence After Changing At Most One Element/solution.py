class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        prefix_arr = [[1, 0] for _ in range(n)] # at i-th index, store longest arithmetic subarray ending at nums[i], with [length, arithmetic difference]

        res = 1

        for i in range(1, n):
            diff = nums[i] - nums[i - 1]

            if prefix_arr[i - 1][1] == diff:
                prefix_arr[i] = [prefix_arr[i - 1][0] + 1, diff]
            else:
                prefix_arr[i] = [2, diff]
            
            res = max(res, prefix_arr[i][0])
        
        # if entire array is already an arithemetic subarray
        if res == n:
            return n
        
        # the element adjacent to longest arithmetic subarray can be modified - increment by 1
        res += 1

        suffix_arr = [[1, 0] for _ in range(n)] # at i-th index, store longest arithmetic subarray starting at nums[i], with [length, arithmetic difference]

        for i in range(n - 2, -1, -1):
            diff = nums[i + 1] - nums[i]

            if suffix_arr[i + 1][1] == diff:
                suffix_arr[i] = [suffix_arr[i + 1][0] + 1, diff]
            else:
                suffix_arr[i] = [2, diff]
        
        # enumerate array element modification
        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]

            # modified element must be integer (divisible by 2)
            if diff % 2 != 0:
                continue
            
            diff //= 2

            # case 1 - append 2 elements to left arithmetic subarray
            if prefix_arr[i - 1][1] == diff:
                res = max(res, prefix_arr[i - 1][0] + 2)
            
            # case 2 - prepend 2 elements to right arithmetic subarray
            if suffix_arr[i + 1][1] == diff:
                res = max(res, suffix_arr[i + 1][0] + 2)
            
            # case 3 - connect the left and right arithmetic subarrays
            if prefix_arr[i - 1][1] == diff and suffix_arr[i + 1][1] == diff:
                res = max(res, prefix_arr[i - 1][0] + suffix_arr[i + 1][0] + 1)
        
        return res

