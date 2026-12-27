#花算法（一般图匹配，无现成实现）

from collections import deque

from ..core.algorithm import Algorithm


class Blossom(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        vertices = list(self.graph.vertices())
        count = len(vertices)
        index = {v: i for i, v in enumerate(vertices)}
        adjacency = [[] for _ in range(count)]
        for u, v, weight in self.graph.edges():
            if u == v:
                continue
            a = index[u]
            b = index[v]
            adjacency[a].append(b)
            adjacency[b].append(a)
        match = [-1] * count
        for root in range(count):
            if match[root] == -1:
                self._augment(root, count, adjacency, match)
        return {vertices[i]: vertices[match[i]] for i in range(count) if match[i] != -1}

    def _augment(self, root, count, adjacency, match):
        base = list(range(count))
        parent = [-1] * count
        used = [False] * count
        used[root] = True
        queue = deque([root])

        def lca(a, b):
            seen = [False] * count
            while True:
                a = base[a]
                seen[a] = True
                if match[a] == -1:
                    break
                a = parent[match[a]]
            while True:
                b = base[b]
                if seen[b]:
                    return b
                b = parent[match[b]]

        def mark_path(v, b, child):
            while base[v] != b:
                blossom[base[v]] = True
                blossom[base[match[v]]] = True
                parent[v] = child
                child = match[v]
                v = parent[match[v]]

        while queue:
            v = queue.popleft()
            for to in adjacency[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and parent[match[to]] != -1):
                    curbase = lca(v, to)
                    blossom = [False] * count
                    mark_path(v, curbase, to)
                    mark_path(to, curbase, v)
                    for i in range(count):
                        if blossom[base[i]]:
                            base[i] = curbase
                            if not used[i]:
                                used[i] = True
                                queue.append(i)
                elif parent[to] == -1:
                    parent[to] = v
                    if match[to] == -1:
                        u = to
                        while u != -1:
                            previous = parent[u]
                            following = match[previous] if previous != -1 else -1
                            match[u] = previous
                            if previous != -1:
                                match[previous] = u
                            u = following
                        return
                    used[match[to]] = True
                    queue.append(match[to])
