#DFSCV算法（判断是否为割点）

import sys

from ..core.algorithm import Algorithm


class DFSCV(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        sys.setrecursionlimit(max(sys.getrecursionlimit(), len(self.graph) * 2 + 100))
        discovered = {}
        low = {}
        parent = {}
        children = {}
        cut = set()
        time = 0

        def visit(u):
            nonlocal time
            time += 1
            discovered[u] = time
            low[u] = time
            children[u] = 0
            for v in self.graph.neighbors(u):
                if v not in discovered:
                    parent[v] = u
                    children[u] += 1
                    visit(v)
                    low[u] = min(low[u], low[v])
                    if u not in parent and children[u] > 1:
                        cut.add(u)
                    if u in parent and low[v] >= discovered[u]:
                        cut.add(u)
                elif v != parent.get(u):
                    low[u] = min(low[u], discovered[v])

        for u in self.graph.vertices():
            if u not in discovered:
                visit(u)
        return cut
