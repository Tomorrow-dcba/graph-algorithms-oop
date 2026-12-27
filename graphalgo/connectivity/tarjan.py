#塔尔真强连通分支算法（含DFSSCC算法）

import sys

from ..core.algorithm import Algorithm


class TarjanSCC(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if not self.graph.directed:
            raise ValueError("graph must be directed")
        graph = self.graph
        if len(graph) + 10 > sys.getrecursionlimit():
            sys.setrecursionlimit(len(graph) + 10)
        index = {}
        low = {}
        on_stack = set()
        stack = []
        components = []
        counter = [0]

        def dfs(u):
            index[u] = counter[0]
            low[u] = counter[0]
            counter[0] += 1
            stack.append(u)
            on_stack.add(u)
            for v in graph.neighbors(u):
                if v not in index:
                    dfs(v)
                    low[u] = min(low[u], low[v])
                elif v in on_stack:
                    low[u] = min(low[u], index[v])
            if low[u] == index[u]:
                component = []
                while True:
                    v = stack.pop()
                    on_stack.remove(v)
                    component.append(v)
                    if v == u:
                        break
                components.append(component)

        for v in graph.vertices():
            if v not in index:
                dfs(v)
        return components
