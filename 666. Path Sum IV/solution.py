class Solution:
    def pathSum(self, nums: List[int]) -> int:
        values = {n // 10: n % 10 for n in nums}

        def dfs(key, total):
            if key not in values:
                return 0
            
            total += values[key]

            d, p = divmod(key, 10)

            left = (d + 1) * 10 + 2 * p - 1
            right = left + 1

            if left not in values and right not in values:
                return total
            
            return dfs(left, total) + dfs(right, total)
        
        return dfs(11, 0)
