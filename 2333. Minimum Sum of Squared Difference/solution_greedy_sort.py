class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        diffs = sorted((abs(a - b) for a, b in zip(nums1, nums2)), reverse=True)
        diffs.append(0)
        n = len(diffs) - 1
        k = k1 + k2

        res = 0
        i = 0
        carry = 0
        while i < n:
            j = i
            while j < n and diffs[j] == diffs[i]:
                j += 1
            cnt = (j - i) + carry
            nxt = diffs[j]
            cost = cnt * (diffs[i] - nxt)

            if k >= cost:
                k -= cost
                carry = cnt
                i = j
            else:
                q, r = divmod(k, cnt)
                res += r * (diffs[i] - q - 1) ** 2
                res += (cnt - r) * (diffs[i] - q) ** 2
                i = j
                break

        for d in diffs[i:n]:
            res += d * d

        return res
