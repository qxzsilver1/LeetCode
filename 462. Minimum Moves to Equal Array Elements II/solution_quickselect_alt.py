class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        k = len(nums) // 2
        lo, hi = 0, len(nums) - 1

        while lo < hi:
            pivot = nums[(lo + hi) // 2]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if nums[i] < pivot:
                    nums[lt], nums[i] = nums[i], nums[lt]
                    lt += 1
                    i += 1
                elif nums[i] > pivot:
                    nums[i], nums[gt] = nums[gt], nums[i]
                    gt -= 1
                else:
                    i += 1

            if k < lt:
                hi = lt - 1
            elif k > gt:
                lo = gt + 1
            else:
                break

        median = nums[k]
        return sum(abs(num - median) for num in nums)
