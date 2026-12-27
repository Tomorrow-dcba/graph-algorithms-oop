#计算最小点支配集的近似算法

from ..core.algorithm import Algorithm


class MinDominatingSet(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        order = {v: i for i, v in enumerate(self.graph.vertices())}
        remaining = set(order)
        chosen = set()
        while remaining:
            v = max(remaining, key=lambda x: (self._degree_in(x, remaining), -order[x]))
            chosen.add(v)
            remaining.discard(v)
            for u in self.graph.neighbors(v):
                remaining.discard(u)
        return chosen

    def _degree_in(self, vertex, remaining):
        degree = 0
        for u in self.graph.neighbors(vertex):
            if u in remaining:
                degree += 1
        return degree
