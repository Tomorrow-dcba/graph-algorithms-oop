#埃德蒙兹-约翰逊算法（求赋权图的欧拉回路）

import heapq

from ..core.algorithm import Algorithm


class EdmondsJohnson(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        vertices = list(self.graph.vertices())
        if not vertices:
            return []
        for u, v, weight in self.graph.edges():
            if weight < 0:
                raise ValueError("negative edge weight")
        self._check_connected()
        edges = list(self.graph.edges())
        odd = [v for v in vertices if self.graph.degree(v) % 2 == 1]
        extra = self._matching_paths(odd) if odd else []
        multiedges = edges + extra
        circuit = self._euler_circuit(multiedges, vertices)
        if len(circuit) != len(multiedges) + 1:
            raise ValueError("failed to build Euler circuit")
        return circuit

    def _check_connected(self):
        vertices = list(self.graph.vertices())
        if not vertices:
            return
        seen = {vertices[0]}
        stack = [vertices[0]]
        while stack:
            u = stack.pop()
            for v in self.graph.neighbors(u):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) != len(vertices):
            raise ValueError("graph is disconnected")

    def _dijkstra(self, source):
        dist = {v: float("inf") for v in self.graph.vertices()}
        parent = {v: None for v in self.graph.vertices()}
        dist[source] = 0
        counter = 0
        heap = [(0, counter, source)]
        while heap:
            d, order, u = heapq.heappop(heap)
            if d > dist[u]:
                continue
            for v in self.graph.neighbors(u):
                nd = d + self.graph.weight(u, v)
                if nd < dist[v]:
                    dist[v] = nd
                    parent[v] = u
                    counter += 1
                    heapq.heappush(heap, (nd, counter, v))
        return dist, parent

    def _path_edges(self, parent, source, target):
        path = []
        v = target
        while v != source:
            u = parent[v]
            if u is None:
                raise ValueError("no path between odd vertices")
            path.append((u, v, self.graph.weight(u, v)))
            v = u
        path.reverse()
        return path

    def _matching_paths(self, odd):
        k = len(odd)
        dist = {}
        parent = {}
        for u in odd:
            d, p = self._dijkstra(u)
            dist[u] = d
            parent[u] = p
        full = 1 << k
        best = [None] * full
        choice = [None] * full
        best[0] = 0
        for mask in range(full):
            if best[mask] is None:
                continue
            i = 0
            while i < k and mask & (1 << i):
                i += 1
            if i == k:
                continue
            for j in range(i + 1, k):
                if mask & (1 << j):
                    continue
                nmask = mask | (1 << i) | (1 << j)
                cost = best[mask] + dist[odd[i]][odd[j]]
                if best[nmask] is None or cost < best[nmask]:
                    best[nmask] = cost
                    choice[nmask] = (mask, i, j)
        result = []
        mask = full - 1
        while mask:
            previous, i, j = choice[mask]
            result.extend(self._path_edges(parent[odd[i]], odd[i], odd[j]))
            mask = previous
        return result

    def _euler_circuit(self, edges, vertices):
        adjacency = {v: [] for v in vertices}
        for index, (u, v, weight) in enumerate(edges):
            adjacency[u].append((v, index))
            adjacency[v].append((u, index))
        used = [False] * len(edges)
        start = next((v for v in vertices if adjacency[v]), vertices[0])
        stack = [start]
        circuit = []
        while stack:
            u = stack[-1]
            while adjacency[u] and used[adjacency[u][-1][1]]:
                adjacency[u].pop()
            if adjacency[u]:
                v, index = adjacency[u].pop()
                if used[index]:
                    continue
                used[index] = True
                stack.append(v)
            else:
                circuit.append(stack.pop())
        circuit.reverse()
        return circuit
