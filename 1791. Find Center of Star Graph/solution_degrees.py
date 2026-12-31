class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        degrees = defaultdict(int)

        for edge in edges:
            degrees[edge[0]] += 1
            degrees[edge[1]] += 1
        
        for node, cnt in degrees.items():
            if cnt == len(edges):
                return node
        
        return -1
