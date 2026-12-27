#Bellman-Ford算法（单源最短路，含Initialize-Single-Source和Relax）

from ..core.algorithm import Algorithm


class BellmanFord(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self, source):
        if source not in self.graph:
            raise ValueError("source not in graph")
        vertices = list(self.graph.vertices())
        edges = []
        for u, v, weight in self.graph.edges():
            edges.append((u, v, weight))
            if not self.graph.directed:
                edges.append((v, u, weight))
        dist = {v: float("inf") for v in vertices}
        parent = {v: None for v in vertices}
        dist[source] = 0
        for _ in range(len(vertices) - 1):
            changed = False
            for u, v, weight in edges:
                if dist[u] != float("inf") and dist[u] + weight < dist[v]:
                    dist[v] = dist[u] + weight
                    parent[v] = u
                    changed = True
            if not changed:
                break
        for u, v, weight in edges:
            if dist[u] != float("inf") and dist[u] + weight < dist[v]:
                return dist, parent, False
        return dist, parent, True
