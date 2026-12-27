#匈牙利算法（二分图匹配，其中包含了DFSAP算法）

from ..core.algorithm import Algorithm
from ..core.bipartite import BipartiteGraph


class Hungarian(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if not isinstance(self.graph, BipartiteGraph):
            raise ValueError("graph must be bipartite")
        match_left = {u: None for u in self.graph.left}
        match_right = {v: None for v in self.graph.right}
        for u in self.graph.left:
            if match_left[u] is None:
                self._find_path(u, match_left, match_right, set())
        return {u: v for u, v in match_left.items() if v is not None}

    def _find_path(self, u, match_left, match_right, visited):
        for v in self.graph.neighbors(u):
            if v in visited:
                continue
            visited.add(v)
            if match_right[v] is None or self._find_path(match_right[v], match_left, match_right, visited):
                match_left[u] = v
                match_right[v] = u
                return True
        return False
