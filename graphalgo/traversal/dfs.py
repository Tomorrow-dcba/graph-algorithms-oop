#DFS算法（深度优先搜索）

from ..core.algorithm import Algorithm


class DFS(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self, start):
        if start not in self.graph:
            raise ValueError("start node not in graph")
        visited = []
        seen = set()
        stack = [start]
        while stack:
            node = stack.pop()
            if node in seen:
                continue
            seen.add(node)
            visited.append(node)
            neighbors = list(self.graph.neighbors(node))
            for neighbor in reversed(neighbors):
                if neighbor not in seen:
                    stack.append(neighbor)
        return visited
