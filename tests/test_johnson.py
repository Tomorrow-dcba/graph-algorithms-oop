#Johnson算法（多源最短路）

import unittest

from graphalgo import DiGraph
from graphalgo.shortest_path.bellman_ford import BellmanFord
from graphalgo.shortest_path.johnson import Johnson


class JohnsonTest(unittest.TestCase):
    def build_graph(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 1)
        graph.add_edge(0, 2, 4)
        graph.add_edge(1, 2, -2)
        graph.add_edge(2, 3, 1)
        graph.add_edge(3, 0, 5)
        return graph

    def test_matches_bellman_ford(self):
        graph = self.build_graph()
        dist, negative = Johnson(graph).run()
        self.assertFalse(negative)
        for source in graph.vertices():
            expected, parent, ok = BellmanFord(graph).run(source)
            self.assertTrue(ok)
            for target in graph.vertices():
                self.assertEqual(dist[source][target], expected[target])

    def test_negative_cycle(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 1)
        graph.add_edge(1, 2, -2)
        graph.add_edge(2, 0, -1)
        dist, negative = Johnson(graph).run()
        self.assertTrue(negative)
        self.assertIsNone(dist)

    def test_unreachable_pair(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 2)
        graph.add_vertex(2)
        dist, negative = Johnson(graph).run()
        self.assertFalse(negative)
        self.assertEqual(dist[0][1], 2)
        self.assertEqual(dist[2][0], float("inf"))


if __name__ == "__main__":
    unittest.main()
