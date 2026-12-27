#计算最小边覆盖集的算法

from ..core.algorithm import Algorithm
from ..matching.blossom import Blossom


class MinEdgeCover(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        vertices = list(self.graph.vertices())
        for v in vertices:
            if self.graph.degree(v) == 0:
                raise ValueError("graph has an isolated vertex")
        matching = Blossom(self.graph).run()
        chosen = []
        keys = set()
        covered = set()
        for u, v in matching.items():
            key = frozenset((u, v))
            if key in keys:
                continue
            keys.add(key)
            chosen.append((u, v))
            covered.add(u)
            covered.add(v)
        for v in vertices:
            if v in covered:
                continue
            for u in self.graph.neighbors(v):
                key = frozenset((u, v))
                if key not in keys:
                    keys.add(key)
                    chosen.append((u, v))
                    covered.add(u)
                    covered.add(v)
                    break
        return chosen
