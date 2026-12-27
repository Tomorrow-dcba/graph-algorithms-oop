#迪杰斯特拉算法（单源最短路）

import heapq

from ..core.algorithm import Algorithm


class Dijkstra(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self, source):
        if source not in self.graph:
            raise ValueError("source not in graph")
        for u, v, weight in self.graph.edges():
            if weight < 0:
                raise ValueError("negative edge weight")
        dist = {v: float("inf") for v in self.graph.vertices()}
        parent = {v: None for v in self.graph.vertices()}
        dist[source] = 0
        counter = 0
        heap = [(0, counter, source)]
        while heap:
            d, order, u = heapq.heappop(heap)
            if d > dist[u]:
                continue
            for v in self.graph.neighbors(u):
                nd = d + self.graph.weight(u, v)
                if nd < dist[v]:
                    dist[v] = nd
                    parent[v] = u
                    counter += 1
                    heapq.heappush(heap, (nd, counter, v))
        return dist, parent
