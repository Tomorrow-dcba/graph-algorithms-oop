#霍普克罗夫特-卡普算法（二分图匹配，含HKInit,HKBFS,HKPaths，其中HKPaths未展示）

import unittest

from graphalgo import Graph, BipartiteGraph
from graphalgo.matching.hopcroft_karp import HopcroftKarp


class HopcroftKarpTest(unittest.TestCase):
    def assert_matching(self, graph, matching):
        used = set()
        for u, v in matching.items():
            self.assertIn(u, graph.left)
            self.assertIn(v, graph.right)
            self.assertTrue(graph.has_edge(u, v))
            self.assertNotIn(v, used)
            used.add(v)

    def test_complete_bipartite(self):
        graph = BipartiteGraph([0, 1, 2], [3, 4, 5])
        for u in (0, 1, 2):
            for v in (3, 4, 5):
                graph.add_edge(u, v)
        matching = HopcroftKarp(graph).run()
        self.assertEqual(len(matching), 3)
        self.assert_matching(graph, matching)

    def test_shared_neighbor(self):
        graph = BipartiteGraph([0, 1, 2], [3, 4])
        graph.add_edge(0, 3)
        graph.add_edge(1, 3)
        graph.add_edge(1, 4)
        graph.add_edge(2, 4)
        matching = HopcroftKarp(graph).run()
        self.assertEqual(len(matching), 2)
        self.assert_matching(graph, matching)

    def test_larger_graph(self):
        left = list(range(8))
        right = list(range(100, 108))
        graph = BipartiteGraph(left, right)
        for i in left:
            for j in range(max(0, i - 1), min(8, i + 2)):
                graph.add_edge(i, right[j])
        matching = HopcroftKarp(graph).run()
        self.assertEqual(len(matching), 8)
        self.assert_matching(graph, matching)

    def test_single_edge(self):
        graph = BipartiteGraph([0], [1])
        graph.add_edge(0, 1)
        self.assertEqual(HopcroftKarp(graph).run(), {0: 1})

    def test_no_edges(self):
        graph = BipartiteGraph([0, 1], [2, 3])
        self.assertEqual(HopcroftKarp(graph).run(), {})

    def test_not_bipartite_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            HopcroftKarp(graph).run()


if __name__ == "__main__":
    unittest.main()
