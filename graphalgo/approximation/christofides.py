#克里斯托菲德斯-谢尔久科夫算法（求哈密尔顿圈的近似算法）

import heapq

from ..core.algorithm import Algorithm


class Christofides(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        vertices = list(self.graph.vertices())
        if not vertices:
            return [], 0
        for u, v, weight in self.graph.edges():
            if weight < 0:
                raise ValueError("negative edge weight")
        self._check_complete(vertices)
        if len(vertices) == 1:
            return [vertices[0], vertices[0]], 0
        tree = self._minimum_spanning_tree(vertices)
        odd = [v for v in vertices if self._tree_degree(tree, v) % 2 == 1]
        matching = self._minimum_matching(odd)
        multiedges = tree + matching
        circuit = self._euler_circuit(vertices, multiedges)
        tour = []
        seen = set()
        for v in circuit:
            if v not in seen:
                seen.add(v)
                tour.append(v)
        tour.append(tour[0])
        total = 0
        for i in range(len(tour) - 1):
            total += self.graph.weight(tour[i], tour[i + 1])
        return tour, total

    def _check_complete(self, vertices):
        for i, u in enumerate(vertices):
            for v in vertices[i + 1:]:
                if not self.graph.has_edge(u, v):
                    raise ValueError("graph must be complete")

    def _minimum_spanning_tree(self, vertices):
        start = vertices[0]
        visited = {start}
        heap = []
        counter = 0
        chosen = []
        for v in self.graph.neighbors(start):
            counter += 1
            heapq.heappush(heap, (self.graph.weight(start, v), counter, start, v))
        while heap and len(visited) < len(vertices):
            weight, order, u, v = heapq.heappop(heap)
            if v in visited:
                continue
            visited.add(v)
            chosen.append((u, v, weight))
            for w in self.graph.neighbors(v):
                if w not in visited:
                    counter += 1
                    heapq.heappush(heap, (self.graph.weight(v, w), counter, v, w))
        return chosen

    def _tree_degree(self, tree, vertex):
        degree = 0
        for u, v, weight in tree:
            if u == vertex or v == vertex:
                degree += 1
        return degree

    def _minimum_matching(self, odd):
        count = len(odd)
        if count == 0:
            return []
        full = 1 << count
        best = [None] * full
        choice = [None] * full
        best[0] = 0
        for mask in range(full):
            if best[mask] is None:
                continue
            i = 0
            while i < count and mask & (1 << i):
                i += 1
            if i == count:
                continue
            for j in range(i + 1, count):
                if mask & (1 << j):
                    continue
                nmask = mask | (1 << i) | (1 << j)
                cost = best[mask] + self.graph.weight(odd[i], odd[j])
                if best[nmask] is None or cost < best[nmask]:
                    best[nmask] = cost
                    choice[nmask] = (i, j)
        result = []
        mask = full - 1
        while mask:
            i, j = choice[mask]
            result.append((odd[i], odd[j], self.graph.weight(odd[i], odd[j])))
            mask ^= (1 << i) | (1 << j)
        return result

    def _euler_circuit(self, vertices, edges):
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
                used[index] = True
                stack.append(v)
            else:
                circuit.append(stack.pop())
        circuit.reverse()
        return circuit
