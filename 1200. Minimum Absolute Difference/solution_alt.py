class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        arr.sort()
        gap = min(arr[i] - arr[i - 1] for i in range(1, len(arr)))
        return [[a, b] for a, b in zip(arr, arr[1:]) if b - a == gap]
