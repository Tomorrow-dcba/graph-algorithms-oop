#计算强连通分量的算法

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.connectivity.strong_orientation import StrongOrientation
from graphalgo.connectivity.tarjan import TarjanSCC


class StrongOrientationTest(unittest.TestCase):
    def assert_strongly_connected(self, graph):
        components = TarjanSCC(graph).run()
        self.assertEqual(len(components), 1)

    def test_cycle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        graph.add_edge(3, 0)
        directed = StrongOrientation(graph).run()
        self.assertEqual(len(list(directed.edges())), 4)
        self.assert_strongly_connected(directed)

    def test_triangle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        directed = StrongOrientation(graph).run()
        self.assertEqual(len(list(directed.edges())), 3)
        self.assert_strongly_connected(directed)

    def test_figure_eight(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        graph.add_edge(0, 3)
        graph.add_edge(3, 4)
        graph.add_edge(4, 0)
        directed = StrongOrientation(graph).run()
        self.assert_strongly_connected(directed)
        self.assertEqual(len(list(directed.edges())), 6)

    def test_complete_graph(self):
        graph = Graph()
        for u in range(4):
            for v in range(u + 1, 4):
                graph.add_edge(u, v)
        directed = StrongOrientation(graph).run()
        self.assert_strongly_connected(directed)
        self.assertEqual(len(list(directed.edges())), 6)

    def test_bridge_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        graph.add_edge(3, 4)
        graph.add_edge(4, 5)
        graph.add_edge(5, 3)
        graph.add_edge(0, 3)
        with self.assertRaises(ValueError):
            StrongOrientation(graph).run()

    def test_disconnected_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        graph.add_edge(3, 4)
        graph.add_edge(4, 5)
        graph.add_edge(5, 3)
        with self.assertRaises(ValueError):
            StrongOrientation(graph).run()

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            StrongOrientation(graph).run()

    def test_empty_graph(self):
        directed = StrongOrientation(Graph()).run()
        self.assertEqual(len(directed), 0)


if __name__ == "__main__":
    unittest.main()
