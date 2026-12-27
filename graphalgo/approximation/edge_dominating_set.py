#计算最小边支配集（即极大边独立集）的近似算法

from ..core.algorithm import Algorithm


class EdgeDominatingSet(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        matching = []
        saturated = set()
        for u, v, weight in self.graph.edges():
            if u not in saturated and v not in saturated:
                matching.append((u, v))
                saturated.add(u)
                saturated.add(v)
        return matching
