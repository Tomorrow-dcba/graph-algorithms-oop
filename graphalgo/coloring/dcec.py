#DCEC算法（找二分图正常delta边颜色的分治算法，含MDMatching算法，EulerPartition算法）

from ..core.algorithm import Algorithm
from ..core.bipartite import BipartiteGraph


class DCEC(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if not isinstance(self.graph, BipartiteGraph):
            raise ValueError("graph must be bipartite")
        if len(list(self.graph.edges())) == 0:
            return {}
        self.colors = {}
        self.counter = 0
        self.delta = max(self.graph.degree(v) for v in self.graph.vertices())
        self._color_graph(self.graph)
        result = {}
        for u, v, weight in self.graph.edges():
            result[(u, v)] = self.colors[frozenset((u, v))]
        return result

    def _color_graph(self, graph):
        edges = list(graph.edges())
        if not edges:
            return
        delta = max(graph.degree(v) for v in graph.vertices())
        if delta == 1:
            self.counter += 1
            for u, v, weight in edges:
                self.colors[frozenset((u, v))] = self.counter
            return
        remaining = graph
        if delta % 2 == 1:
            matching = self._md_matching(graph)
            self.counter += 1
            matched = set()
            for u, v in matching:
                key = frozenset((u, v))
                self.colors[key] = self.counter
                matched.add(key)
            left = [(u, v, weight) for u, v, weight in edges if frozenset((u, v)) not in matched]
            remaining = self._build(graph, left)
        first, second = self._euler_partition(remaining)
        self._color_graph(self._build(graph, first))
        self._color_graph(self._build(graph, second))

    def _build(self, graph, edges):
        other = BipartiteGraph(graph.left, graph.right)
        for u, v, weight in edges:
            other.add_edge(u, v, weight)
        return other

    def _md_matching(self, graph):
        delta = max(graph.degree(v) for v in graph.vertices())
        left = set(graph.left)
        right = set(graph.right)
        low_left = {u for u in left if graph.degree(u) < delta}
        m1 = {}
        if low_left != left:
            other = BipartiteGraph(left - low_left, right)
            for u, v, weight in graph.edges():
                if u not in low_left:
                    other.add_edge(u, v, weight)
            m1 = self._maximum_matching(other)
        low_right = {v for v in right if graph.degree(v) < delta}
        m2 = {}
        if low_right != right:
            other = BipartiteGraph(left, right - low_right)
            for u, v, weight in graph.edges():
                if v not in low_right:
                    other.add_edge(u, v, weight)
            m2 = self._maximum_matching(other)
        first = {frozenset((u, v)): (u, v) for u, v in m1.items()}
        second = {frozenset((u, v)): (u, v) for u, v in m2.items()}
        common = set(first) & set(second)
        difference = set(first) ^ set(second)
        orientation = dict(first)
        orientation.update(second)
        adjacency = {}
        for key in difference:
            u, v = orientation[key]
            adjacency.setdefault(u, []).append((v, key))
            adjacency.setdefault(v, []).append((u, key))
        seen = set()
        for start in adjacency:
            if start in seen:
                continue
            ordered = self._order_component(start, adjacency, seen)
            even = [ordered[i] for i in range(0, len(ordered), 2)]
            odd = [ordered[i] for i in range(1, len(ordered), 2)]
            if self._covered_delta(odd, graph, delta) > self._covered_delta(even, graph, delta):
                common.update(odd)
            else:
                common.update(even)
        return [orientation[key] for key in common]

    def _maximum_matching(self, graph):
        match_left = {u: None for u in graph.left}
        match_right = {v: None for v in graph.right}
        for u in graph.left:
            if match_left[u] is None:
                self._augment(u, graph, match_left, match_right, set())
        return {u: v for u, v in match_left.items() if v is not None}

    def _augment(self, u, graph, match_left, match_right, visited):
        for v in graph.neighbors(u):
            if v in visited:
                continue
            visited.add(v)
            if match_right[v] is None or self._augment(match_right[v], graph, match_left, match_right, visited):
                match_left[u] = v
                match_right[v] = u
                return True
        return False

    def _order_component(self, start, adjacency, seen):
        members = set()
        pending = [start]
        while pending:
            current = pending.pop()
            if current in members:
                continue
            members.add(current)
            for v, key in adjacency[current]:
                if v not in members:
                    pending.append(v)
        endpoints = [v for v in members if len(adjacency[v]) == 1]
        current = endpoints[0] if endpoints else start
        ordered = []
        used = set()
        while True:
            seen.add(current)
            nxt = None
            for v, key in adjacency[current]:
                if key not in used:
                    nxt = (v, key)
                    break
            if nxt is None:
                break
            used.add(nxt[1])
            ordered.append(nxt[1])
            current = nxt[0]
        return ordered

    def _covered_delta(self, edges, graph, delta):
        covered = set()
        for key in edges:
            for v in key:
                if graph.degree(v) == delta:
                    covered.add(v)
        return len(covered)

    def _euler_partition(self, graph):
        edges = list(graph.edges())
        adjacency = {v: [] for v in graph.vertices()}
        for index, (u, v, weight) in enumerate(edges):
            adjacency[u].append((v, index))
            adjacency[v].append((u, index))
        dummy = object()
        odd = [v for v in graph.vertices() if graph.degree(v) % 2 == 1]
        adjacency[dummy] = []
        index = len(edges)
        for v in odd:
            adjacency[v].append((dummy, index))
            adjacency[dummy].append((v, index))
            index += 1
        remaining = set(range(index))
        first = []
        second = []
        while remaining:
            start = None
            if any(edge in remaining for _, edge in adjacency[dummy]):
                start = dummy
            else:
                for v in adjacency:
                    if v is dummy:
                        continue
                    if any(edge in remaining for _, edge in adjacency[v]):
                        start = v
                        break
            if start is None:
                break
            stack = [(start, None)]
            tour = []
            while stack:
                current, incoming = stack[-1]
                while adjacency[current]:
                    v, edge = adjacency[current][-1]
                    if edge in remaining:
                        break
                    adjacency[current].pop()
                if adjacency[current]:
                    v, edge = adjacency[current][-1]
                    remaining.remove(edge)
                    stack.append((v, edge))
                else:
                    stack.pop()
                    if incoming is not None:
                        tour.append(incoming)
            tour.reverse()
            for position, edge in enumerate(tour):
                if edge >= len(edges):
                    continue
                u, v, weight = edges[edge]
                if position % 2 == 0:
                    first.append((u, v, weight))
                else:
                    second.append((u, v, weight))
        return first, second
