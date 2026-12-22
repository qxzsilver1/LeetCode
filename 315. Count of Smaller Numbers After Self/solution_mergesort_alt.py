class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        n = len(nums)
        counts = [0] * n
        idx = list(range(n))
        tmp = [0] * n

        def sort(l, r):
            if r - l <= 1:
                return
            m = (l + r) // 2
            sort(l, m)
            sort(m, r)

            i, j, k = l, m, l
            while i < m or j < r:
                if j == r or (i < m and nums[idx[i]] <= nums[idx[j]]):
                    counts[idx[i]] += j - m
                    tmp[k] = idx[i]
                    i += 1
                else:
                    tmp[k] = idx[j]
                    j += 1
                k += 1

            idx[l:r] = tmp[l:r]

        sort(0, n)
        
        return counts
