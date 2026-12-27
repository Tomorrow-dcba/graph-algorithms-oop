#Floyd-Warshall算法（多源最短路）

from ..core.algorithm import Algorithm


class FloydWarshall(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        vertices = list(self.graph.vertices())
        inf = float("inf")
        dist = {u: {v: inf for v in vertices} for u in vertices}
        for u in vertices:
            dist[u][u] = 0
        for u, v, weight in self.graph.edges():
            if weight < dist[u][v]:
                dist[u][v] = weight
            if not self.graph.directed and weight < dist[v][u]:
                dist[v][u] = weight
        for k in vertices:
            for i in vertices:
                dik = dist[i][k]
                if dik == inf:
                    continue
                for j in vertices:
                    nd = dik + dist[k][j]
                    if nd < dist[i][j]:
                        dist[i][j] = nd
        negative_cycle = any(dist[v][v] < 0 for v in vertices)
        return dist, negative_cycle
