#希尔霍尔策算法（找欧拉迹）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.euler.hierholzer import Hierholzer


class HierholzerTest(unittest.TestCase):
    def assert_trail(self, graph, trail):
        edges = list(graph.edges())
        self.assertEqual(len(trail), len(edges) + 1)
        remaining = {}
        for u, v, weight in edges:
            remaining[(u, v)] = remaining.get((u, v), 0) + 1
            if not graph.directed:
                remaining[(v, u)] = remaining.get((v, u), 0) + 1
        for i in range(len(trail) - 1):
            key = (trail[i], trail[i + 1])
            self.assertIn(key, remaining)
            self.assertEqual(remaining[key], 1)
            del remaining[key]
            if not graph.directed:
                del remaining[(key[1], key[0])]

    def test_undirected_cycle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        graph.add_edge(3, 0)
        trail = Hierholzer(graph).run()
        self.assertEqual(trail[0], trail[-1])
        self.assert_trail(graph, trail)

    def test_undirected_trail(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        trail = Hierholzer(graph).run()
        self.assertEqual(set([trail[0], trail[-1]]), {0, 3})
        self.assert_trail(graph, trail)

    def test_directed_cycle(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        trail = Hierholzer(graph).run()
        self.assertEqual(trail[0], trail[-1])
        self.assert_trail(graph, trail)

    def test_directed_degree_mismatch(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(1, 0)
        with self.assertRaises(ValueError):
            Hierholzer(graph).run()

    def test_four_odd_vertices_rejected(self):
        graph = Graph()
        for i in range(1, 5):
            graph.add_edge(0, i)
        with self.assertRaises(ValueError):
            Hierholzer(graph).run()

    def test_empty_graph(self):
        self.assertEqual(Hierholzer(Graph()).run(), [])


if __name__ == "__main__":
    unittest.main()
