#塔尔真强连通分支算法（含DFSSCC算法）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.connectivity.tarjan import TarjanSCC


class TarjanTest(unittest.TestCase):
    def components(self, graph):
        return {frozenset(component) for component in TarjanSCC(graph).run()}

    def test_clrs_graph(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        graph.add_edge(1, 3)
        graph.add_edge(3, 4)
        graph.add_edge(4, 3)
        graph.add_edge(4, 5)
        graph.add_edge(5, 6)
        graph.add_edge(6, 5)
        graph.add_edge(6, 7)
        expected = {
            frozenset({0, 1, 2}),
            frozenset({3, 4}),
            frozenset({5, 6}),
            frozenset({7}),
        }
        self.assertEqual(self.components(graph), expected)

    def test_single_cycle(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        self.assertEqual(self.components(graph), {frozenset({0, 1, 2})})

    def test_dag(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(1, 2)
        expected = {frozenset({0}), frozenset({1}), frozenset({2})}
        self.assertEqual(self.components(graph), expected)

    def test_isolated_vertices(self):
        graph = DiGraph()
        graph.add_vertex(0)
        graph.add_vertex(1)
        expected = {frozenset({0}), frozenset({1})}
        self.assertEqual(self.components(graph), expected)

    def test_undirected_graph_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            TarjanSCC(graph).run()

    def test_empty_graph(self):
        self.assertEqual(TarjanSCC(DiGraph()).run(), [])


if __name__ == "__main__":
    unittest.main()
