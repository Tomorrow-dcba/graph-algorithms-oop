#Bellman-Ford算法（单源最短路，含Initialize-Single-Source和Relax）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.shortest_path.bellman_ford import BellmanFord


class BellmanFordTest(unittest.TestCase):
    def test_graph_with_negative_edges(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 6)
        graph.add_edge(0, 2, 7)
        graph.add_edge(1, 2, 8)
        graph.add_edge(1, 3, 5)
        graph.add_edge(1, 4, -4)
        graph.add_edge(2, 3, -3)
        graph.add_edge(2, 4, 9)
        graph.add_edge(3, 1, -2)
        graph.add_edge(4, 0, 2)
        graph.add_edge(4, 3, 7)
        dist, parent, ok = BellmanFord(graph).run(0)
        self.assertTrue(ok)
        self.assertEqual(dist, {0: 0, 1: 2, 2: 7, 3: 4, 4: -2})

    def test_negative_cycle(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 1)
        graph.add_edge(1, 2, -2)
        graph.add_edge(2, 1, -1)
        dist, parent, ok = BellmanFord(graph).run(0)
        self.assertFalse(ok)

    def test_undirected_negative_edge_is_negative_cycle(self):
        graph = Graph()
        graph.add_edge(0, 1, -1)
        dist, parent, ok = BellmanFord(graph).run(0)
        self.assertFalse(ok)

    def test_positive_undirected_graph(self):
        graph = Graph()
        graph.add_edge(0, 1, 2)
        graph.add_edge(1, 2, 3)
        graph.add_edge(0, 2, 10)
        dist, parent, ok = BellmanFord(graph).run(0)
        self.assertTrue(ok)
        self.assertEqual(dist, {0: 0, 1: 2, 2: 5})

    def test_unreachable_vertex(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 2)
        graph.add_vertex(2)
        dist, parent, ok = BellmanFord(graph).run(0)
        self.assertTrue(ok)
        self.assertEqual(dist[2], float("inf"))


if __name__ == "__main__":
    unittest.main()
