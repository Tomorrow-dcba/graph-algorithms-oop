#DFSBlk算法（找块）

import sys

from ..core.algorithm import Algorithm


class DFSBlk(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        sys.setrecursionlimit(max(sys.getrecursionlimit(), len(self.graph) * 2 + 100))
        discovered = {}
        low = {}
        parent = {}
        stack = []
        blocks = []
        time = 0

        def visit(u):
            nonlocal time
            time += 1
            discovered[u] = time
            low[u] = time
            for v in self.graph.neighbors(u):
                if v not in discovered:
                    parent[v] = u
                    stack.append((u, v))
                    visit(v)
                    low[u] = min(low[u], low[v])
                    if low[v] >= discovered[u]:
                        block = []
                        while True:
                            edge = stack.pop()
                            block.append(edge)
                            if edge == (u, v) or edge == (v, u):
                                break
                        blocks.append(block)
                elif v != parent.get(u) and discovered[v] < discovered[u]:
                    stack.append((u, v))
                    low[u] = min(low[u], discovered[v])

        for u in self.graph.vertices():
            if u not in discovered:
                visit(u)
        return blocks
