#求哈密尔顿圈的最近邻点算法（近似算法）

import math
import unittest

from graphalgo import Graph, DiGraph
from graphalgo.approximation.tsp_nearest_neighbor import NearestNeighborTSP


class NearestNeighborTSPTest(unittest.TestCase):
    def build_square(self):
        points = {0: (0, 0), 1: (1, 0), 2: (1, 1), 3: (0, 1)}
        graph = Graph()
        for u in range(4):
            for v in range(u + 1, 4):
                graph.add_edge(u, v, math.dist(points[u], points[v]))
        return graph

    def test_square_from_zero(self):
        graph = self.build_square()
        tour, total = NearestNeighborTSP(graph).run(0)
        self.assertEqual(tour, [0, 1, 2, 3, 0])
        self.assertAlmostEqual(total, 4.0)

    def test_square_from_one(self):
        graph = self.build_square()
        tour, total = NearestNeighborTSP(graph).run(1)
        self.assertEqual(tour, [1, 0, 3, 2, 1])
        self.assertAlmostEqual(total, 4.0)

    def test_triangle(self):
        graph = Graph()
        graph.add_edge(0, 1, 3)
        graph.add_edge(1, 2, 4)
        graph.add_edge(2, 0, 5)
        tour, total = NearestNeighborTSP(graph).run(0)
        self.assertEqual(tour, [0, 1, 2, 0])
        self.assertEqual(total, 12)

    def test_default_start(self):
        graph = self.build_square()
        tour, total = NearestNeighborTSP(graph).run()
        self.assertEqual(tour[0], 0)
        self.assertEqual(tour[0], tour[-1])
        self.assertAlmostEqual(total, 4.0)

    def test_single_vertex(self):
        graph = Graph()
        graph.add_vertex(0)
        self.assertEqual(NearestNeighborTSP(graph).run(), ([0, 0], 0))

    def test_empty_graph(self):
        self.assertEqual(NearestNeighborTSP(Graph()).run(), ([], 0))

    def test_incomplete_graph_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        with self.assertRaises(ValueError):
            NearestNeighborTSP(graph).run(0)

    def test_negative_weight_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1, -1)
        with self.assertRaises(ValueError):
            NearestNeighborTSP(graph).run(0)

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            NearestNeighborTSP(graph).run(0)

    def test_missing_start_rejected(self):
        graph = self.build_square()
        with self.assertRaises(ValueError):
            NearestNeighborTSP(graph).run(9)


if __name__ == "__main__":
    unittest.main()
