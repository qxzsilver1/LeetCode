class Solution:
    def maxAmount(self, initialCurrency: str, pairs1: List[List[str]], rates1: List[float], pairs2: List[List[str]], rates2: List[float]) -> float:
        def amounts(pairs, rates):
            graph = defaultdict(list)
            
            for (start, target), rate in zip(pairs, rates):
                graph[start].append((target, rate))
                graph[target].append((start, 1 / rate))

            amount = {initialCurrency: 1.0}
            stack = [initialCurrency]
            
            while stack:
                cur = stack.pop()
                
                for nxt, rate in graph[cur]:
                    if nxt not in amount:
                        amount[nxt] = amount[cur] * rate
                        stack.append(nxt)
            return amount

        day1 = amounts(pairs1, rates1)
        day2 = amounts(pairs2, rates2)
        
        return max(day1[c] / day2[c] for c in day1 if c in day2)
