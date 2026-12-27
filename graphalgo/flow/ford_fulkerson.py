#福特-法尔克森算法（计算最大流）

from collections import deque

from ..core.algorithm import Algorithm


class FordFulkerson(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self, source, sink):
        if not self.graph.directed:
            raise ValueError("graph must be directed")
        if source not in self.graph or sink not in self.graph:
            raise ValueError("source or sink not in graph")
        if source == sink:
            raise ValueError("source and sink must differ")
        capacity = {}
        for u, v, weight in self.graph.edges():
            if weight < 0:
                raise ValueError("negative capacity")
            capacity[(u, v)] = weight
        flow = {edge: 0 for edge in capacity}
        total = 0
        while True:
            parent = {source: None}
            queue = deque([source])
            while queue and sink not in parent:
                u = queue.popleft()
                for v in self._adjacent(u):
                    if v in parent:
                        continue
                    if self._residual(u, v, capacity, flow) > 0:
                        parent[v] = u
                        queue.append(v)
            if sink not in parent:
                break
            delta = None
            v = sink
            while parent[v] is not None:
                u = parent[v]
                remaining = self._residual(u, v, capacity, flow)
                delta = remaining if delta is None else min(delta, remaining)
                v = u
            v = sink
            while parent[v] is not None:
                u = parent[v]
                self._push(u, v, delta, capacity, flow)
                v = u
            total += delta
        return total, {edge: value for edge, value in flow.items() if value > 0}

    def _adjacent(self, u):
        result = set(self.graph.neighbors(u))
        result.update(self.graph.predecessors(u))
        return result

    def _residual(self, u, v, capacity, flow):
        value = 0
        if (u, v) in capacity:
            value += capacity[(u, v)] - flow[(u, v)]
        if (v, u) in capacity:
            value += flow[(v, u)]
        return value

    def _push(self, u, v, delta, capacity, flow):
        if (u, v) in capacity:
            forward = min(delta, capacity[(u, v)] - flow[(u, v)])
            flow[(u, v)] += forward
            delta -= forward
        if delta > 0 and (v, u) in capacity:
            flow[(v, u)] -= delta
