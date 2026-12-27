#求哈密尔顿圈的最近邻点算法（近似算法）

from ..core.algorithm import Algorithm


class NearestNeighborTSP(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self, start=None):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        vertices = list(self.graph.vertices())
        if not vertices:
            return [], 0
        for u, v, weight in self.graph.edges():
            if weight < 0:
                raise ValueError("negative edge weight")
        if start is None:
            start = vertices[0]
        if start not in self.graph:
            raise ValueError("start not in graph")
        self._check_complete(vertices)
        if len(vertices) == 1:
            return [start, start], 0
        index = {v: i for i, v in enumerate(vertices)}
        unvisited = set(vertices)
        unvisited.remove(start)
        tour = [start]
        total = 0
        current = start
        while unvisited:
            nxt = min(unvisited, key=lambda v: (self.graph.weight(current, v), index[v]))
            total += self.graph.weight(current, nxt)
            tour.append(nxt)
            unvisited.remove(nxt)
            current = nxt
        total += self.graph.weight(current, start)
        tour.append(start)
        return tour, total

    def _check_complete(self, vertices):
        for i, u in enumerate(vertices):
            for v in vertices[i + 1:]:
                if not self.graph.has_edge(u, v):
                    raise ValueError("graph must be complete")
