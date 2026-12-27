#米什拉-格赖斯算法

from ..core.algorithm import Algorithm


class MishraGries(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        for v in self.graph.vertices():
            if self.graph.has_edge(v, v):
                raise ValueError("graph has a self-loop")
        self.colors = {}
        if len(self.graph) == 0:
            return {}
        self.delta = max(self.graph.degree(v) for v in self.graph.vertices())
        for u, v, weight in list(self.graph.edges()):
            if self._color_of(u, v) != 0:
                continue
            self._color_edge(u, v)
        result = {}
        for u, v, weight in self.graph.edges():
            color = self._color_of(u, v)
            if color == 0:
                raise ValueError("failed to color every edge")
            result[(u, v)] = color
        return result

    def _color_edge(self, u, v):
        fan = [v]
        in_fan = {v}
        while True:
            last = fan[-1]
            nxt = None
            for w in self.graph.neighbors(u):
                if w in in_fan:
                    continue
                color = self._color_of(u, w)
                if color != 0 and self._is_free(last, color):
                    nxt = w
                    break
            if nxt is None:
                break
            fan.append(nxt)
            in_fan.add(nxt)
        first = self._free_color(fan[-1])
        second = self._free_color(u)
        self._flip_path(u, first, second)
        k = 0
        while k < len(fan):
            edge_color = self._color_of(u, fan[k])
            if edge_color == first or self._is_free(fan[k], first):
                break
            k += 1
        if k == len(fan):
            k = len(fan) - 1
        for j in range(k):
            self._set_color(u, fan[j], self._color_of(u, fan[j + 1]))
        self._set_color(u, fan[k], first)

    def _flip_path(self, start, first, second):
        path = []
        current = start
        wanted = first
        visited = set()
        while True:
            nxt = None
            for w in self.graph.neighbors(current):
                if self._color_of(current, w) != wanted:
                    continue
                key = frozenset((current, w))
                if key in visited:
                    continue
                nxt = w
                break
            if nxt is None:
                break
            key = frozenset((current, nxt))
            visited.add(key)
            path.append((current, nxt, wanted))
            current = nxt
            wanted = second if wanted == first else first
        for u, v, color in path:
            self._set_color(u, v, second if color == first else first)

    def _color_of(self, u, v):
        return self.colors.get(frozenset((u, v)), 0)

    def _set_color(self, u, v, color):
        key = frozenset((u, v))
        if color == 0:
            self.colors.pop(key, None)
        else:
            self.colors[key] = color

    def _is_free(self, vertex, color):
        for u in self.graph.neighbors(vertex):
            if self._color_of(vertex, u) == color:
                return False
        return True

    def _free_color(self, vertex):
        for color in range(1, self.delta + 2):
            if self._is_free(vertex, color):
                return color
        return self.delta + 1
