#弗勒里算法（找欧拉迹）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.euler.fleury import Fleury


class FleuryTest(unittest.TestCase):
    def assert_trail(self, graph, trail):
        edges = list(graph.edges())
        self.assertEqual(len(trail), len(edges) + 1)
        remaining = {}
        for u, v, weight in edges:
            remaining[(u, v)] = remaining.get((u, v), 0) + 1
            remaining[(v, u)] = remaining.get((v, u), 0) + 1
        for i in range(len(trail) - 1):
            key = (trail[i], trail[i + 1])
            self.assertIn(key, remaining)
            self.assertEqual(remaining[key], 1)
            del remaining[key]
            del remaining[(key[1], key[0])]

    def test_cycle_circuit(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        graph.add_edge(3, 0)
        trail = Fleury(graph).run()
        self.assertEqual(trail[0], trail[-1])
        self.assert_trail(graph, trail)

    def test_path_trail(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        trail = Fleury(graph).run()
        self.assertEqual(set([trail[0], trail[-1]]), {0, 3})
        self.assert_trail(graph, trail)

    def test_four_odd_vertices_rejected(self):
        graph = Graph()
        for i in range(1, 5):
            graph.add_edge(0, i)
        with self.assertRaises(ValueError):
            Fleury(graph).run()

    def test_disconnected_graph_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(2, 3)
        with self.assertRaises(ValueError):
            Fleury(graph).run()

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            Fleury(graph).run()

    def test_empty_graph(self):
        self.assertEqual(Fleury(Graph()).run(), [])


if __name__ == "__main__":
    unittest.main()
