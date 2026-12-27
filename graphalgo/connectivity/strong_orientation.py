#计算强连通定向的算法

import sys

from ..core.algorithm import Algorithm
from ..core.graph import DiGraph


class StrongOrientation(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        vertices = list(self.graph.vertices())
        if not vertices:
            return DiGraph()
        if len(vertices) + 10 > sys.getrecursionlimit():
            sys.setrecursionlimit(len(vertices) + 10)
        parent = {}
        depth = {}
        low = {}
        bridges = []
        seen = set()

        def dfs(u, level):
            seen.add(u)
            depth[u] = level
            low[u] = level
            for v in self.graph.neighbors(u):
                if v not in seen:
                    parent[v] = u
                    dfs(v, level + 1)
                    low[u] = min(low[u], low[v])
                    if low[v] > depth[u]:
                        bridges.append((u, v))
                elif parent.get(u) != v:
                    low[u] = min(low[u], depth[v])

        dfs(vertices[0], 0)
        if len(seen) != len(vertices):
            raise ValueError("graph is disconnected")
        if bridges:
            raise ValueError("graph has a bridge")
        directed = DiGraph()
        for v in vertices:
            directed.add_vertex(v)
        for u, v, weight in self.graph.edges():
            if parent.get(v) == u:
                directed.add_edge(u, v, weight)
            elif parent.get(u) == v:
                directed.add_edge(v, u, weight)
            elif depth[u] >= depth[v]:
                directed.add_edge(u, v, weight)
            else:
                directed.add_edge(v, u, weight)
        return directed
