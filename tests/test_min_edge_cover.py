#计算最小边覆盖集的算法

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.approximation.min_edge_cover import MinEdgeCover


class MinEdgeCoverTest(unittest.TestCase):
    def assert_cover(self, graph, chosen):
        covered = set()
        used = set()
        for u, v in chosen:
            self.assertTrue(graph.has_edge(u, v))
            key = frozenset((u, v))
            self.assertNotIn(key, used)
            used.add(key)
            covered.add(u)
            covered.add(v)
        self.assertEqual(covered, set(graph.vertices()))

    def test_path3(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        chosen = MinEdgeCover(graph).run()
        self.assertEqual(len(chosen), 2)
        self.assert_cover(graph, chosen)

    def test_path4(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        chosen = MinEdgeCover(graph).run()
        self.assertEqual(len(chosen), 2)
        self.assert_cover(graph, chosen)

    def test_path6(self):
        graph = Graph()
        graph.add_edge(1, 2)
        graph.add_edge(3, 4)
        graph.add_edge(0, 1)
        graph.add_edge(2, 3)
        graph.add_edge(4, 5)
        chosen = MinEdgeCover(graph).run()
        self.assertEqual(len(chosen), 3)
        self.assert_cover(graph, chosen)

    def test_star(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(0, 3)
        chosen = MinEdgeCover(graph).run()
        self.assertEqual(len(chosen), 3)
        self.assert_cover(graph, chosen)

    def test_triangle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        chosen = MinEdgeCover(graph).run()
        self.assertEqual(len(chosen), 2)
        self.assert_cover(graph, chosen)

    def test_single_edge(self):
        graph = Graph()
        graph.add_edge(0, 1)
        self.assertEqual(MinEdgeCover(graph).run(), [(0, 1)])

    def test_empty_graph(self):
        self.assertEqual(MinEdgeCover(Graph()).run(), [])

    def test_isolated_vertex_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_vertex(2)
        with self.assertRaises(ValueError):
            MinEdgeCover(graph).run()

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            MinEdgeCover(graph).run()


if __name__ == "__main__":
    unittest.main()
