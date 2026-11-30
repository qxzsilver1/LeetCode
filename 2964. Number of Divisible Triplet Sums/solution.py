class Solution:
    def divisibleTripletCount(self, nums: List[int], d: int) -> int:
        answer = 0
        
        for i in range(len(nums)):
            seen = {}
            
            for k in range(i + 1, len(nums)):
                need = (-nums[i] - nums[k]) % d
                answer += seen.get(need, 0)
                remainder = nums[k] % d
                seen[remainder] = seen.get(remainder, 0) + 1
        
        return answer
