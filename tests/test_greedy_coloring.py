#计算正常Chi点染色的近似算法

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.approximation.greedy_coloring import GreedyColoring


class GreedyColoringTest(unittest.TestCase):
    def assert_coloring(self, graph):
        colors = GreedyColoring(graph).run()
        self.assertEqual(set(colors), set(graph.vertices()))
        for u, v, weight in graph.edges():
            self.assertNotEqual(colors[u], colors[v])
        if len(graph):
            delta = max(graph.degree(v) for v in graph.vertices())
        else:
            delta = 0
        self.assertLessEqual(max(colors.values(), default=0), delta + 1)
        return colors

    def test_k4(self):
        graph = Graph()
        for u in range(4):
            for v in range(u + 1, 4):
                graph.add_edge(u, v)
        colors = self.assert_coloring(graph)
        self.assertEqual(len(set(colors.values())), 4)

    def test_cycle4(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        graph.add_edge(3, 0)
        colors = self.assert_coloring(graph)
        self.assertEqual(len(set(colors.values())), 2)

    def test_cycle5(self):
        graph = Graph()
        for u in range(5):
            graph.add_edge(u, (u + 1) % 5)
        colors = self.assert_coloring(graph)
        self.assertEqual(len(set(colors.values())), 3)

    def test_path(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        colors = self.assert_coloring(graph)
        self.assertEqual(len(set(colors.values())), 2)

    def test_complete_bipartite(self):
        graph = Graph()
        for u in (0, 1, 2):
            for v in (3, 4, 5):
                graph.add_edge(u, v)
        colors = self.assert_coloring(graph)
        self.assertEqual(len(set(colors.values())), 2)

    def test_empty_graph_with_vertices(self):
        graph = Graph()
        for v in range(4):
            graph.add_vertex(v)
        colors = self.assert_coloring(graph)
        self.assertEqual(set(colors.values()), {1})

    def test_single_vertex(self):
        graph = Graph()
        graph.add_vertex(0)
        self.assertEqual(GreedyColoring(graph).run(), {0: 1})

    def test_empty_graph(self):
        self.assertEqual(GreedyColoring(Graph()).run(), {})

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            GreedyColoring(graph).run()

    def test_self_loop_rejected(self):
        graph = Graph()
        graph.add_edge(0, 0)
        with self.assertRaises(ValueError):
            GreedyColoring(graph).run()


if __name__ == "__main__":
    unittest.main()
