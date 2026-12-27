from .graph import Graph


class BipartiteGraph(Graph):
    def __init__(self, left=(), right=()):
        super().__init__()
        self.left = set(left)
        self.right = set(right)
        for v in self.left:
            self.add_vertex(v)
        for v in self.right:
            self.add_vertex(v)

    def add_edge(self, u, v, weight=1):
        if u in self.left and v in self.right:
            pass
        elif u in self.right and v in self.left:
            u, v = v, u
        else:
            raise ValueError("edge must connect left and right")
        super().add_edge(u, v, weight)

    def left_neighbors(self, u):
        if u not in self.left:
            raise ValueError("vertex is not in the left part")
        return self.neighbors(u)
