#希尔霍尔策算法（找欧拉迹）

from ..core.algorithm import Algorithm


class Hierholzer(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self, start=None):
        edge_count = len(list(self.graph.edges()))
        if edge_count == 0:
            return []
        if self.graph.directed:
            self._check_directed_degrees()
        else:
            odd = [v for v in self.graph.vertices() if self.graph.degree(v) % 2 == 1]
            if len(odd) not in (0, 2):
                raise ValueError("graph has no Euler trail")
            if start is None:
                start = odd[0] if odd else next(v for v in self.graph.vertices() if self.graph.degree(v) > 0)
        if start is None:
            start = next(v for v in self.graph.vertices() if self.graph.degree(v) > 0)
        graph = self.graph.copy()
        stack = [start]
        circuit = []
        while stack:
            u = stack[-1]
            degree = graph.out_degree(u) if self.graph.directed else graph.degree(u)
            if degree > 0:
                v = next(iter(graph.neighbors(u)))
                graph.remove_edge(u, v)
                stack.append(v)
            else:
                circuit.append(stack.pop())
        circuit.reverse()
        if len(circuit) != edge_count + 1:
            raise ValueError("graph has no Euler trail")
        return circuit

    def _check_directed_degrees(self):
        for v in self.graph.vertices():
            if self.graph.in_degree(v) != self.graph.out_degree(v):
                raise ValueError("graph has no Euler circuit")
