#霍普克罗夫特-卡普算法（二分图匹配，含HKInit,HKBFS,HKPaths，其中HKPaths未展示）

from collections import deque

from ..core.algorithm import Algorithm
from ..core.bipartite import BipartiteGraph


class HopcroftKarp(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if not isinstance(self.graph, BipartiteGraph):
            raise ValueError("graph must be bipartite")
        self.match_left = {u: None for u in self.graph.left}
        self.match_right = {v: None for v in self.graph.right}
        self.dist = {}
        while self._bfs():
            for u in self.graph.left:
                if self.match_left[u] is None:
                    self._dfs(u)
        return {u: v for u, v in self.match_left.items() if v is not None}

    def _bfs(self):
        queue = deque()
        found = False
        for u in self.graph.left:
            if self.match_left[u] is None:
                self.dist[u] = 0
                queue.append(u)
            else:
                self.dist[u] = -1
        while queue:
            u = queue.popleft()
            for v in self.graph.neighbors(u):
                w = self.match_right[v]
                if w is None:
                    found = True
                elif self.dist[w] == -1:
                    self.dist[w] = self.dist[u] + 1
                    queue.append(w)
        return found

    def _dfs(self, u):
        for v in self.graph.neighbors(u):
            w = self.match_right[v]
            if w is None or (self.dist.get(w, -1) == self.dist[u] + 1 and self._dfs(w)):
                self.match_left[u] = v
                self.match_right[v] = u
                return True
        self.dist[u] = -1
        return False
