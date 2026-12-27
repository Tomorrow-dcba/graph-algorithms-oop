#Floyd-Warshall算法（多源最短路）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.shortest_path.floyd_warshall import FloydWarshall


class FloydWarshallTest(unittest.TestCase):
    def test_directed_graph(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 3)
        graph.add_edge(0, 3, 7)
        graph.add_edge(1, 0, 8)
        graph.add_edge(1, 2, 2)
        graph.add_edge(2, 0, 5)
        graph.add_edge(2, 3, 1)
        graph.add_edge(3, 0, 2)
        dist, negative = FloydWarshall(graph).run()
        self.assertFalse(negative)
        self.assertEqual(dist[0][0], 0)
        self.assertEqual(dist[0][2], 5)
        self.assertEqual(dist[0][3], 6)
        self.assertEqual(dist[2][2], 0)
        self.assertEqual(dist[2][0], 3)

    def test_undirected_graph(self):
        graph = Graph()
        graph.add_edge(0, 1, 1)
        graph.add_edge(1, 2, 2)
        graph.add_edge(0, 2, 5)
        dist, negative = FloydWarshall(graph).run()
        self.assertFalse(negative)
        self.assertEqual(dist[0][2], 3)
        self.assertEqual(dist[2][0], 3)

    def test_negative_cycle(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 1)
        graph.add_edge(1, 2, -3)
        graph.add_edge(2, 0, 1)
        dist, negative = FloydWarshall(graph).run()
        self.assertTrue(negative)

    def test_unreachable_pair(self):
        graph = DiGraph()
        graph.add_vertex(0)
        graph.add_vertex(1)
        dist, negative = FloydWarshall(graph).run()
        self.assertFalse(negative)
        self.assertEqual(dist[0][1], float("inf"))


if __name__ == "__main__":
    unittest.main()
