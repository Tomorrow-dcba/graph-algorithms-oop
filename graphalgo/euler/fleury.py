#弗勒里算法（找欧拉迹）

from ..core.algorithm import Algorithm


class Fleury(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        edge_count = len(list(self.graph.edges()))
        if edge_count == 0:
            return []
        odd = [v for v in self.graph.vertices() if self.graph.degree(v) % 2 == 1]
        if len(odd) not in (0, 2):
            raise ValueError("graph has no Euler trail")
        start = odd[0] if odd else next(v for v in self.graph.vertices() if self.graph.degree(v) > 0)
        self._check_connected(start)
        graph = self.graph.copy()
        trail = [start]
        u = start
        while graph.degree(u) > 0:
            neighbors = list(graph.neighbors(u))
            chosen = None
            for v in neighbors:
                if not self._is_bridge(graph, u, v):
                    chosen = v
                    break
            if chosen is None:
                chosen = neighbors[0]
            graph.remove_edge(u, chosen)
            trail.append(chosen)
            u = chosen
        if len(trail) != edge_count + 1:
            raise ValueError("graph has no Euler trail")
        return trail

    def _is_bridge(self, graph, u, v):
        if graph.degree(u) == 1:
            return True
        seen = {u}
        stack = [u]
        while stack:
            x = stack.pop()
            for y in graph.neighbors(x):
                if (x == u and y == v) or (x == v and y == u):
                    continue
                if y == v:
                    return False
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        return True

    def _check_connected(self, start):
        seen = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for v in self.graph.neighbors(u):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        for v in self.graph.vertices():
            if self.graph.degree(v) > 0 and v not in seen:
                raise ValueError("graph is disconnected")
