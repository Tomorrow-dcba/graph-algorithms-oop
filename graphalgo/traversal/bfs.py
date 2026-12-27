#BFS算法（广度优先搜索）

from collections import deque

from ..core.algorithm import Algorithm


class BFS(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self, start):
        if start not in self.graph:
            raise ValueError("start node not in graph")
        order = []
        distance = {start: 0}
        queue = deque([start])
        while queue:
            u = queue.popleft()
            order.append(u)
            for v in self.graph.neighbors(u):
                if v not in distance:
                    distance[v] = distance[u] + 1
                    queue.append(v)
        return order, distance
