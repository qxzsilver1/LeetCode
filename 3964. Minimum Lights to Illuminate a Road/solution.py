class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        
        diff_arr = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff_arr[max(0, i - v)] += 1
                diff_arr[min(n, i + v + 1)] -= 1
        
        diff_arr[n] += 1

        is_lit = 0
        segment_len = 0

        res = 0

        for d in diff_arr:
            is_lit += d

            if is_lit > 0:
                res += (segment_len + 2) // 3
                segment_len = 0
            else:
                segment_len += 1
        
        return res
