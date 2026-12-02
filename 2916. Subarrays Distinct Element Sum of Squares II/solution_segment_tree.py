class SegmentTree:
    def __init__(self, N):
        self.n = N
        self.tree = [0] * (4 * N)
        self.lazy = [0] * (4 * N)

    def propagate(self, treeidx, lo, hi):
        if self.lazy[treeidx] != 0:
            self.tree[treeidx] += self.lazy[treeidx] * (hi - lo + 1)
            if lo != hi:
                self.lazy[2 * treeidx + 1] += self.lazy[treeidx]
                self.lazy[2 * treeidx + 2] += self.lazy[treeidx]
            self.lazy[treeidx] = 0

    def update(self, treeidx, lo, hi, left, right, val):
        self.propagate(treeidx, lo, hi)
        if lo > right or hi < left:
            return
        if lo >= left and hi <= right:
            self.lazy[treeidx] += val
            self.propagate(treeidx, lo, hi)
            return
        mid = (lo + hi) // 2
        self.update(2 * treeidx + 1, lo, mid, left, right, val)
        self.update(2 * treeidx + 2, mid + 1, hi, left, right, val)
        self.tree[treeidx] = self.tree[2 * treeidx + 1] + self.tree[2 * treeidx + 2]

    def query(self, treeidx, lo, hi, left, right):
        self.propagate(treeidx, lo, hi)
        if lo > right or hi < left:
            return 0
        if lo >= left and hi <= right:
            return self.tree[treeidx]
        mid = (lo + hi) // 2
        return (self.query(2 * treeidx + 1, lo, mid, left, right) +
                self.query(2 * treeidx + 2, mid + 1, hi, left, right))

    def update_range(self, left, right, val):
        self.update(0, 0, self.n - 1, left, right, val)

    def query_range(self, left, right):
        return self.query(0, 0, self.n - 1, left, right)

class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        MOD = 10 **9 + 7
        segTree = SegmentTree(n)
        
        last = [-1] * 100001
        cur = res = 0
        
        for i in range(n):
            l = last[nums[i]] + 1
            cur += 2 * segTree.query_range(l, i) + (i - l + 1)
            res += cur
            segTree.update_range(l, i, 1)
            last[nums[i]] = i
        
        return res % MOD
