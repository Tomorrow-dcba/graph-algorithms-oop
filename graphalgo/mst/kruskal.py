#克拉斯克尔算法（求最小生成树）

from ..core.algorithm import Algorithm
from ..core.union_find import UnionFind


class Kruskal(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        edges = sorted(self.graph.edges(), key=lambda edge: edge[2])
        forest = UnionFind()
        chosen = []
        total = 0
        for u, v, weight in edges:
            if forest.union(u, v):
                chosen.append((u, v, weight))
                total += weight
        return total, chosen
