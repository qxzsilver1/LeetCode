class Solution:
    def nthUglyNumber(self, n: int) -> int:
        nums = set()
        nums.add(1)

        curr_num = 1

        for i in range(n):
            curr_num = min(nums)
            nums.remove(curr_num)

            nums.add(2 * curr_num)
            nums.add(3 * curr_num)
            nums.add(5 * curr_num)
        
        return curr_num
