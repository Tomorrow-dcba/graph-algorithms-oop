#计算正常Chi点染色的近似算法

from ..core.algorithm import Algorithm


class GreedyColoring(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        for v in self.graph.vertices():
            if self.graph.has_edge(v, v):
                raise ValueError("graph has a self-loop")
        order = {v: i for i, v in enumerate(self.graph.vertices())}
        vertices = sorted(order, key=lambda v: (-self.graph.degree(v), order[v]))
        colors = {}
        for v in vertices:
            used = set()
            for u in self.graph.neighbors(v):
                if u in colors:
                    used.add(colors[u])
            color = 1
            while color in used:
                color += 1
            colors[v] = color
        return colors
