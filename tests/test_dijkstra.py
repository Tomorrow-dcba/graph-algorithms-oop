#迪杰斯特拉算法（单源最短路）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.shortest_path.dijkstra import Dijkstra


class DijkstraTest(unittest.TestCase):
    def build_clrs_graph(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 10)
        graph.add_edge(0, 4, 5)
        graph.add_edge(1, 2, 1)
        graph.add_edge(4, 1, 3)
        graph.add_edge(4, 2, 9)
        graph.add_edge(4, 3, 2)
        graph.add_edge(2, 3, 4)
        graph.add_edge(3, 0, 7)
        graph.add_edge(3, 2, 6)
        return graph

    def test_clrs_graph(self):
        dist, parent = Dijkstra(self.build_clrs_graph()).run(0)
        expected = {0: 0, 1: 8, 2: 9, 3: 7, 4: 5}
        self.assertEqual(dist, expected)
        self.assertEqual(parent[1], 4)
        self.assertEqual(parent[2], 1)
        self.assertEqual(parent[3], 4)

    def test_undirected_graph(self):
        graph = Graph()
        graph.add_edge(0, 1, 1)
        graph.add_edge(1, 2, 2)
        graph.add_edge(0, 2, 3)
        dist, parent = Dijkstra(graph).run(0)
        self.assertEqual(dist, {0: 0, 1: 1, 2: 3})

    def test_unreachable_vertex(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 2)
        graph.add_vertex(2)
        dist, parent = Dijkstra(graph).run(0)
        self.assertEqual(dist[2], float("inf"))
        self.assertIsNone(parent[2])

    def test_negative_weight_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1, -1)
        with self.assertRaises(ValueError):
            Dijkstra(graph).run(0)

    def test_missing_source(self):
        graph = DiGraph()
        graph.add_vertex(0)
        with self.assertRaises(ValueError):
            Dijkstra(graph).run(1)


if __name__ == "__main__":
    unittest.main()
