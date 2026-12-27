#DFSCV算法（判断是否为割点）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.traversal.dfscv import DFSCV


class DFSCVTest(unittest.TestCase):
    def test_path(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        self.assertEqual(DFSCV(graph).run(), {1})

    def test_cycle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        self.assertEqual(DFSCV(graph).run(), set())

    def test_star(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(0, 3)
        self.assertEqual(DFSCV(graph).run(), {0})

    def test_single_edge(self):
        graph = Graph()
        graph.add_edge(0, 1)
        self.assertEqual(DFSCV(graph).run(), set())

    def test_disconnected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(3, 4)
        graph.add_edge(4, 5)
        self.assertEqual(DFSCV(graph).run(), {1, 4})

    def test_two_cycles_joined_by_vertex(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        graph.add_edge(0, 3)
        graph.add_edge(3, 4)
        graph.add_edge(4, 0)
        self.assertEqual(DFSCV(graph).run(), {0})

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            DFSCV(graph).run()


if __name__ == "__main__":
    unittest.main()
