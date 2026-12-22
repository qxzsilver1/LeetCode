class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        offset = 10001
        size = 20002
        tree = [0] * (size + 1)
        n = len(nums)
        counts = [0] * n

        for i in range(n - 1, -1, -1):
            total = 0
            j = nums[i] + offset - 1
            while j > 0:
                total += tree[j]
                j -= j & -j
            counts[i] = total

            j = nums[i] + offset
            while j <= size:
                tree[j] += 1
                j += j & -j

        return counts
