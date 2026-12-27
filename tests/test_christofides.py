#克里斯托菲德斯-谢尔久科夫算法（求哈密尔顿圈的近似算法）

import itertools
import math
import random
import unittest

from graphalgo import Graph, DiGraph
from graphalgo.approximation.christofides import Christofides


class ChristofidesTest(unittest.TestCase):
    def assert_tour(self, graph, tour, total):
        vertices = set(graph.vertices())
        self.assertEqual(tour[0], tour[-1])
        self.assertEqual(len(tour), len(vertices) + 1)
        self.assertEqual(set(tour[:-1]), vertices)
        calculated = 0
        for i in range(len(tour) - 1):
            calculated += graph.weight(tour[i], tour[i + 1])
        self.assertAlmostEqual(total, calculated)

    def optimal(self, graph):
        vertices = list(graph.vertices())
        if not vertices:
            return 0
        start = vertices[0]
        best = float("inf")
        for rest in itertools.permutations(vertices[1:]):
            tour = [start] + list(rest)
            total = 0
            for i in range(len(tour)):
                total += graph.weight(tour[i], tour[(i + 1) % len(tour)])
            best = min(best, total)
        return best

    def complete_graph(self, points):
        graph = Graph()
        items = list(points.items())
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                u, a = items[i]
                v, b = items[j]
                graph.add_edge(u, v, math.dist(a, b))
        return graph

    def test_square(self):
        points = {0: (0, 0), 1: (1, 0), 2: (1, 1), 3: (0, 1)}
        graph = self.complete_graph(points)
        tour, total = Christofides(graph).run()
        self.assert_tour(graph, tour, total)
        self.assertAlmostEqual(total, 4.0)
        self.assertAlmostEqual(total, self.optimal(graph))

    def test_triangle(self):
        graph = Graph()
        graph.add_edge(0, 1, 1)
        graph.add_edge(1, 2, 1)
        graph.add_edge(2, 0, 1)
        tour, total = Christofides(graph).run()
        self.assert_tour(graph, tour, total)
        self.assertEqual(total, 3)

    def test_two_vertices(self):
        graph = Graph()
        graph.add_edge(0, 1, 2)
        tour, total = Christofides(graph).run()
        self.assert_tour(graph, tour, total)
        self.assertEqual(total, 4)

    def test_single_vertex(self):
        graph = Graph()
        graph.add_vertex(0)
        self.assertEqual(Christofides(graph).run(), ([0, 0], 0))

    def test_empty_graph(self):
        self.assertEqual(Christofides(Graph()).run(), ([], 0))

    def test_random_euclidean_instances(self):
        generator = random.Random(7)
        for _ in range(5):
            points = {}
            for v in range(6):
                points[v] = (generator.uniform(0, 10), generator.uniform(0, 10))
            graph = self.complete_graph(points)
            tour, total = Christofides(graph).run()
            self.assert_tour(graph, tour, total)
            best = self.optimal(graph)
            self.assertGreaterEqual(total, best - 1e-9)
            self.assertLessEqual(total, 1.5 * best + 1e-9)

    def test_incomplete_graph_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        with self.assertRaises(ValueError):
            Christofides(graph).run()

    def test_negative_weight_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1, -1)
        with self.assertRaises(ValueError):
            Christofides(graph).run()

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            Christofides(graph).run()


if __name__ == "__main__":
    unittest.main()
