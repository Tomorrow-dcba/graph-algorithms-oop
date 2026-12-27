#花算法（一般图匹配，无现成实现）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.matching.blossom import Blossom


class BlossomTest(unittest.TestCase):
    def assert_matching(self, graph, matching):
        used = set()
        for u, v in matching.items():
            self.assertTrue(graph.has_edge(u, v))
            self.assertEqual(matching[v], u)
            used.add(u)
            used.add(v)
        self.assertEqual(len(used), len(matching))

    def test_triangle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        matching = Blossom(graph).run()
        self.assertEqual(len(matching), 2)
        self.assert_matching(graph, matching)

    def test_path(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        matching = Blossom(graph).run()
        self.assertEqual(len(matching), 4)
        self.assert_matching(graph, matching)

    def test_odd_cycle(self):
        graph = Graph()
        for i in range(5):
            graph.add_edge(i, (i + 1) % 5)
        matching = Blossom(graph).run()
        self.assertEqual(len(matching), 4)
        self.assert_matching(graph, matching)

    def test_seven_cycle(self):
        graph = Graph()
        for i in range(7):
            graph.add_edge(i, (i + 1) % 7)
        matching = Blossom(graph).run()
        self.assertEqual(len(matching), 6)
        self.assert_matching(graph, matching)

    def test_blossom_contraction(self):
        graph = Graph()
        for i in range(3):
            graph.add_edge(i, (i + 1) % 3)
        graph.add_edge(1, 3)
        graph.add_edge(3, 4)
        graph.add_edge(4, 5)
        graph.add_edge(5, 3)
        matching = Blossom(graph).run()
        self.assertEqual(len(matching), 6)
        self.assert_matching(graph, matching)

    def test_isolated_vertices(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_vertex(2)
        graph.add_vertex(3)
        matching = Blossom(graph).run()
        self.assertEqual(matching, {0: 1, 1: 0})

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            Blossom(graph).run()

    def test_empty_graph(self):
        self.assertEqual(Blossom(Graph()).run(), {})


if __name__ == "__main__":
    unittest.main()
