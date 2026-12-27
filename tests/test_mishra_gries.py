#米什拉-格赖斯算法

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.coloring.mishra_gries import MishraGries


class MishraGriesTest(unittest.TestCase):
    def assert_coloring(self, graph):
        result = MishraGries(graph).run()
        keys = {frozenset(edge): color for edge, color in result.items()}
        self.assertEqual(len(keys), len(list(graph.edges())))
        for u, v, weight in graph.edges():
            self.assertIn(frozenset((u, v)), keys)
        for key, color in keys.items():
            for v in key:
                for w in graph.neighbors(v):
                    other = frozenset((v, w))
                    if other != key:
                        self.assertNotEqual(keys[other], color)
        if len(graph):
            delta = max(graph.degree(v) for v in graph.vertices())
        else:
            delta = 0
        self.assertLessEqual(max(result.values(), default=0), delta + 1)
        return result

    def test_k4(self):
        graph = Graph()
        for u in range(4):
            for v in range(u + 1, 4):
                graph.add_edge(u, v)
        self.assert_coloring(graph)

    def test_triangle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        result = self.assert_coloring(graph)
        self.assertEqual(len(set(result.values())), 3)

    def test_cycle5(self):
        graph = Graph()
        for u in range(5):
            graph.add_edge(u, (u + 1) % 5)
        result = self.assert_coloring(graph)
        self.assertEqual(len(set(result.values())), 3)

    def test_cycle4(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        graph.add_edge(3, 0)
        result = self.assert_coloring(graph)
        self.assertLessEqual(len(set(result.values())), 3)

    def test_star(self):
        graph = Graph()
        for v in range(1, 5):
            graph.add_edge(0, v)
        result = self.assert_coloring(graph)
        self.assertEqual(len(set(result.values())), 4)

    def test_path(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        result = self.assert_coloring(graph)
        self.assertLessEqual(len(set(result.values())), 3)

    def test_single_edge(self):
        graph = Graph()
        graph.add_edge(0, 1)
        self.assertEqual(MishraGries(graph).run(), {(0, 1): 1})

    def test_disconnected_edges(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(2, 3)
        result = self.assert_coloring(graph)
        self.assertEqual(len(set(result.values())), 1)

    def test_empty_graph(self):
        self.assertEqual(MishraGries(Graph()).run(), {})

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            MishraGries(graph).run()

    def test_self_loop_rejected(self):
        graph = Graph()
        graph.add_edge(0, 0)
        with self.assertRaises(ValueError):
            MishraGries(graph).run()


if __name__ == "__main__":
    unittest.main()
