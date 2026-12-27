#计算最大点独立集的近似算法

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.approximation.max_independent_set import MaxIndependentSet


class MaxIndependentSetTest(unittest.TestCase):
    def assert_independent(self, graph, chosen):
        for u in chosen:
            for v in graph.neighbors(u):
                self.assertNotIn(v, chosen)
        for v in graph.vertices():
            if v in chosen:
                continue
            found = False
            for u in graph.neighbors(v):
                if u in chosen:
                    found = True
                    break
            self.assertTrue(found)

    def test_path4(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        chosen = MaxIndependentSet(graph).run()
        self.assertEqual(chosen, {0, 2})
        self.assert_independent(graph, chosen)

    def test_star(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(0, 3)
        chosen = MaxIndependentSet(graph).run()
        self.assertEqual(chosen, {1, 2, 3})
        self.assert_independent(graph, chosen)

    def test_triangle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        chosen = MaxIndependentSet(graph).run()
        self.assertEqual(len(chosen), 1)
        self.assert_independent(graph, chosen)

    def test_cycle4(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        graph.add_edge(3, 0)
        chosen = MaxIndependentSet(graph).run()
        self.assertEqual(chosen, {0, 2})
        self.assert_independent(graph, chosen)

    def test_empty_graph_with_vertices(self):
        graph = Graph()
        for v in range(4):
            graph.add_vertex(v)
        chosen = MaxIndependentSet(graph).run()
        self.assertEqual(chosen, {0, 1, 2, 3})
        self.assert_independent(graph, chosen)

    def test_empty_graph(self):
        self.assertEqual(MaxIndependentSet(Graph()).run(), set())

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            MaxIndependentSet(graph).run()


if __name__ == "__main__":
    unittest.main()
