#DCEC算法（找二分图正常delta边颜色的分治算法，含MDMatching算法，EulerPartition算法）

import unittest

from graphalgo import BipartiteGraph, Graph
from graphalgo.coloring.dcec import DCEC


class DCECTest(unittest.TestCase):
    def assert_coloring(self, graph):
        result = DCEC(graph).run()
        keys = {frozenset(edge): color for edge, color in result.items()}
        self.assertEqual(len(keys), len(list(graph.edges())))
        delta = max(graph.degree(v) for v in graph.vertices())
        self.assertLessEqual(len(set(result.values())), delta)
        for u, v, weight in graph.edges():
            self.assertIn(frozenset((u, v)), keys)
        for key, color in keys.items():
            for v in key:
                for w in graph.neighbors(v):
                    other = frozenset((v, w))
                    if other != key:
                        self.assertNotEqual(keys[other], color)
        return result

    def test_k23(self):
        graph = BipartiteGraph([0, 1], [2, 3, 4])
        for u in (0, 1):
            for v in (2, 3, 4):
                graph.add_edge(u, v)
        result = self.assert_coloring(graph)
        self.assertEqual(len(set(result.values())), 3)

    def test_k33(self):
        graph = BipartiteGraph([0, 1, 2], [3, 4, 5])
        for u in (0, 1, 2):
            for v in (3, 4, 5):
                graph.add_edge(u, v)
        result = self.assert_coloring(graph)
        self.assertEqual(len(set(result.values())), 3)

    def test_cycle4(self):
        graph = BipartiteGraph([0, 2], [1, 3])
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        graph.add_edge(3, 0)
        result = self.assert_coloring(graph)
        self.assertEqual(len(set(result.values())), 2)

    def test_cycle6(self):
        graph = BipartiteGraph([0, 2, 4], [1, 3, 5])
        for u, v in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]:
            graph.add_edge(u, v)
        result = self.assert_coloring(graph)
        self.assertEqual(len(set(result.values())), 2)

    def test_path(self):
        graph = BipartiteGraph([0, 2], [1, 3])
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        result = self.assert_coloring(graph)
        self.assertEqual(len(set(result.values())), 2)

    def test_star(self):
        graph = BipartiteGraph([0], [1, 2, 3])
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(0, 3)
        result = self.assert_coloring(graph)
        self.assertEqual(len(set(result.values())), 3)

    def test_single_edge(self):
        graph = BipartiteGraph([0], [1])
        graph.add_edge(0, 1)
        self.assertEqual(DCEC(graph).run(), {(0, 1): 1})

    def test_empty_graph(self):
        graph = BipartiteGraph([0, 1], [2, 3])
        self.assertEqual(DCEC(graph).run(), {})

    def test_not_bipartite_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        with self.assertRaises(ValueError):
            DCEC(graph).run()


if __name__ == "__main__":
    unittest.main()
