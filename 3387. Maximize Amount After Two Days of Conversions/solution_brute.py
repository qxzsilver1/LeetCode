class Solution:
    def maxAmount(self, initialCurrency: str, pairs1: List[List[str]], rates1: List[float], pairs2: List[List[str]], rates2: List[float]) -> float:
        def build(pairs, rates):
            graph = defaultdict(list)
            for (start, target), rate in zip(pairs, rates):
                graph[start].append((target, rate))
                graph[target].append((start, 1 / rate))
            return graph

        def explore(graph, source):
            amount = {source: 1.0}
            stack = [source]
            while stack:
                cur = stack.pop()
                for nxt, rate in graph[cur]:
                    if nxt not in amount:
                        amount[nxt] = amount[cur] * rate
                        stack.append(nxt)
            return amount

        graph1 = build(pairs1, rates1)
        graph2 = build(pairs2, rates2)
        day1 = explore(graph1, initialCurrency)

        res = 1.0
        for currency, amt in day1.items():
            day2 = explore(graph2, currency)
            if initialCurrency in day2:
                res = max(res, amt * day2[initialCurrency])
        return res
