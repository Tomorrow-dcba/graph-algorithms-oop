#计算最小点覆盖集的近似算法

from ..core.algorithm import Algorithm


class MinVertexCover(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        cover = set()
        saturated = set()
        for u, v, weight in self.graph.edges():
            if u not in saturated and v not in saturated:
                cover.add(u)
                cover.add(v)
                saturated.add(u)
                saturated.add(v)
        return cover
