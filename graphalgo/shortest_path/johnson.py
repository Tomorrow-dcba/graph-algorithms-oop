#Johnson算法（多源最短路）

import heapq

from ..core.algorithm import Algorithm


class Johnson(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        vertices = list(self.graph.vertices())
        edges = []
        for u, v, weight in self.graph.edges():
            edges.append((u, v, weight))
            if not self.graph.directed:
                edges.append((v, u, weight))
        sentinel = object()
        h = {v: 0 for v in vertices}
        h[sentinel] = 0
        for _ in range(len(vertices)):
            changed = False
            for u, v, weight in edges:
                if h[u] + weight < h[v]:
                    h[v] = h[u] + weight
                    changed = True
            if not changed:
                break
        else:
            for u, v, weight in edges:
                if h[u] + weight < h[v]:
                    return None, True
        result = {}
        for source in vertices:
            dist = {v: float("inf") for v in vertices}
            dist[source] = 0
            counter = 0
            heap = [(0, counter, source)]
            while heap:
                d, order, u = heapq.heappop(heap)
                if d > dist[u]:
                    continue
                for v in self.graph.neighbors(u):
                    weight = self.graph.weight(u, v) + h[u] - h[v]
                    nd = d + weight
                    if nd < dist[v]:
                        dist[v] = nd
                        counter += 1
                        heapq.heappush(heap, (nd, counter, v))
            for v in vertices:
                if dist[v] != float("inf"):
                    dist[v] = dist[v] + h[v] - h[source]
            result[source] = dist
        return result, False
