#普里姆算法（求最小生成树）

import heapq

from ..core.algorithm import Algorithm


class Prim(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self, start=None):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        vertices = list(self.graph.vertices())
        if not vertices:
            return 0, []
        if start is None:
            start = vertices[0]
        if start not in self.graph:
            raise ValueError("start not in graph")
        visited = {start}
        heap = []
        counter = 0
        for v in self.graph.neighbors(start):
            counter += 1
            heapq.heappush(heap, (self.graph.weight(start, v), counter, start, v))
        chosen = []
        total = 0
        while heap and len(visited) < len(vertices):
            weight, order, u, v = heapq.heappop(heap)
            if v in visited:
                continue
            visited.add(v)
            chosen.append((u, v, weight))
            total += weight
            for x in self.graph.neighbors(v):
                if x not in visited:
                    counter += 1
                    heapq.heappush(heap, (self.graph.weight(v, x), counter, v, x))
        if len(visited) != len(vertices):
            raise ValueError("graph is disconnected")
        return total, chosen
