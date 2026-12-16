class Solution:
    def maxAverageRatio(self, classes: list[list[int]], extraStudents: int) -> float:
        max_heap = [] # (- gain, pass_cnt, total_students)

        for passes, totals in classes:
            gain_amount = (passes + 1) / (totals + 1) - (passes / totals)
            max_heap.append((- gain_amount, passes, totals))
        
        heapq.heapify(max_heap)

        for _ in range(extraStudents):
            curr_gain, passes, total_students = heapq.heappop(max_heap)
            
            new_pass, new_total = passes + 1, total_students + 1
            new_gain = (new_pass + 1) / (new_total + 1) - (new_pass / new_total)

            heapq.heappush(max_heap, (- new_gain, new_pass, new_total))
        
        total_pass_ratio = sum(passes / total_students for _, passes, total_students in max_heap)

        return total_pass_ratio / len(classes)
