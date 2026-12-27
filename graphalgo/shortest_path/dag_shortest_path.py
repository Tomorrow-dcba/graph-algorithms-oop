#Dag-Shortest-Path算法（单源最短路）

from collections import deque

from ..core.algorithm import Algorithm


class DagShortestPath(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self, source):
        if not self.graph.directed:
            raise ValueError("graph must be directed")
        if source not in self.graph:
            raise ValueError("source not in graph")
        vertices = list(self.graph.vertices())
        indegree = {v: 0 for v in vertices}
        for u, v, weight in self.graph.edges():
            indegree[v] += 1
        queue = deque([v for v in vertices if indegree[v] == 0])
        order = []
        while queue:
            u = queue.popleft()
            order.append(u)
            for v in self.graph.neighbors(u):
                indegree[v] -= 1
                if indegree[v] == 0:
                    queue.append(v)
        if len(order) != len(vertices):
            raise ValueError("graph contains a cycle")
        dist = {v: float("inf") for v in vertices}
        parent = {v: None for v in vertices}
        dist[source] = 0
        for u in order:
            if dist[u] == float("inf"):
                continue
            for v in self.graph.neighbors(u):
                nd = dist[u] + self.graph.weight(u, v)
                if nd < dist[v]:
                    dist[v] = nd
                    parent[v] = u
        return dist, parent
