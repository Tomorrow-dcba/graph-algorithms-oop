#DFS算法（深度优先搜索）

import unittest

from graphalgo import Graph
from graphalgo.traversal.dfs import DFS


class DFSTest(unittest.TestCase):
    def test_single_node(self):
        graph = Graph()
        graph.add_vertex(0)
        self.assertEqual(DFS(graph).run(0), [0])

    def test_chain(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        self.assertEqual(DFS(graph).run(0), [0, 1, 2])

    def test_branching_preorder(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(1, 3)
        graph.add_edge(1, 4)
        graph.add_edge(2, 5)
        self.assertEqual(DFS(graph).run(0), [0, 1, 3, 4, 2, 5])

    def test_cycle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        self.assertEqual(DFS(graph).run(0), [0, 1, 2])

    def test_diamond(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(1, 3)
        graph.add_edge(2, 3)
        self.assertEqual(DFS(graph).run(0), [0, 1, 3, 2])

    def test_disconnected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(2, 3)
        self.assertEqual(DFS(graph).run(0), [0, 1])

    def test_string_labels(self):
        graph = Graph()
        graph.add_edge("a", "b")
        graph.add_edge("a", "c")
        self.assertEqual(DFS(graph).run("a"), ["a", "b", "c"])

    def test_missing_start(self):
        graph = Graph()
        graph.add_vertex(0)
        with self.assertRaises(ValueError):
            DFS(graph).run(1)


if __name__ == "__main__":
    unittest.main()
