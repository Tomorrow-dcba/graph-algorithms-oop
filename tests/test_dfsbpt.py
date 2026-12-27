#DFSBpt算法（判断是否为二分图）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.traversal.dfsbpt import DFSBpt


class DFSBptTest(unittest.TestCase):
    def test_even_cycle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        graph.add_edge(3, 0)
        ok, color = DFSBpt(graph).run()
        self.assertTrue(ok)
        self.assertEqual(len(set(color.values())), 2)

    def test_odd_cycle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        ok, color = DFSBpt(graph).run()
        self.assertFalse(ok)
        self.assertIsNone(color)

    def test_tree(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(1, 3)
        ok, color = DFSBpt(graph).run()
        self.assertTrue(ok)
        for u, v, weight in graph.edges():
            self.assertNotEqual(color[u], color[v])

    def test_disconnected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(3, 4)
        graph.add_edge(4, 5)
        graph.add_edge(5, 6)
        graph.add_edge(6, 3)
        ok, color = DFSBpt(graph).run()
        self.assertTrue(ok)
        self.assertEqual(len(color), 7)

    def test_isolated_vertices(self):
        graph = Graph()
        graph.add_vertex(0)
        graph.add_vertex(1)
        ok, color = DFSBpt(graph).run()
        self.assertTrue(ok)
        self.assertEqual(color, {0: 0, 1: 0})

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            DFSBpt(graph).run()


if __name__ == "__main__":
    unittest.main()
