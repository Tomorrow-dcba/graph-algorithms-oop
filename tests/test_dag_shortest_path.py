#Dag-Shortest-Path算法（单源最短路）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.shortest_path.dag_shortest_path import DagShortestPath


class DagShortestPathTest(unittest.TestCase):
    def test_dag(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 2)
        graph.add_edge(0, 2, 6)
        graph.add_edge(1, 2, 3)
        graph.add_edge(1, 3, 1)
        graph.add_edge(2, 3, 1)
        dist, parent = DagShortestPath(graph).run(0)
        self.assertEqual(dist, {0: 0, 1: 2, 2: 5, 3: 3})
        self.assertEqual(parent[2], 1)
        self.assertEqual(parent[3], 1)

    def test_cycle_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 1)
        graph.add_edge(1, 0, 1)
        with self.assertRaises(ValueError):
            DagShortestPath(graph).run(0)

    def test_undirected_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1, 1)
        with self.assertRaises(ValueError):
            DagShortestPath(graph).run(0)

    def test_disconnected_dag(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 2)
        graph.add_vertex(2)
        dist, parent = DagShortestPath(graph).run(0)
        self.assertEqual(dist[1], 2)
        self.assertEqual(dist[2], float("inf"))


if __name__ == "__main__":
    unittest.main()
