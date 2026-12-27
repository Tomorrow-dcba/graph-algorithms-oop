#BFS算法（广度优先搜索）

import unittest

from graphalgo import Graph
from graphalgo.traversal.bfs import BFS


class BFSTest(unittest.TestCase):
    def test_path_distances(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        order, distance = BFS(graph).run(0)
        self.assertEqual(order, [0, 1, 2, 3])
        self.assertEqual(distance, {0: 0, 1: 1, 2: 2, 3: 3})

    def test_cycle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        order, distance = BFS(graph).run(0)
        self.assertEqual(order, [0, 1, 2])
        self.assertEqual(distance, {0: 0, 1: 1, 2: 1})

    def test_disconnected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(2, 3)
        order, distance = BFS(graph).run(0)
        self.assertEqual(order, [0, 1])
        self.assertEqual(distance, {0: 0, 1: 1})

    def test_missing_start(self):
        graph = Graph()
        graph.add_vertex(0)
        with self.assertRaises(ValueError):
            BFS(graph).run(1)


if __name__ == "__main__":
    unittest.main()
