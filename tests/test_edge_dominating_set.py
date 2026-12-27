#计算最小边支配集（即极大边独立集）的近似算法

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.approximation.edge_dominating_set import EdgeDominatingSet


class EdgeDominatingSetTest(unittest.TestCase):
    def assert_dominating(self, graph, chosen):
        keys = {frozenset(edge) for edge in chosen}
        used = set()
        for u, v in chosen:
            self.assertTrue(graph.has_edge(u, v))
            key = frozenset((u, v))
            self.assertNotIn(key, used)
            used.add(key)
        for u, v, weight in graph.edges():
            if frozenset((u, v)) in keys:
                continue
            dominated = False
            for a, b in chosen:
                if u in (a, b) or v in (a, b):
                    dominated = True
                    break
            self.assertTrue(dominated)
        for i, (u, v) in enumerate(chosen):
            for a, b in chosen[i + 1:]:
                self.assertEqual(len({u, v} & {a, b}), 0)

    def test_path4(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        chosen = EdgeDominatingSet(graph).run()
        self.assertEqual(len(chosen), 2)
        self.assert_dominating(graph, chosen)

    def test_path3(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        chosen = EdgeDominatingSet(graph).run()
        self.assertEqual(len(chosen), 1)
        self.assert_dominating(graph, chosen)

    def test_triangle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        chosen = EdgeDominatingSet(graph).run()
        self.assertEqual(len(chosen), 1)
        self.assert_dominating(graph, chosen)

    def test_star(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(0, 3)
        chosen = EdgeDominatingSet(graph).run()
        self.assertEqual(len(chosen), 1)
        self.assert_dominating(graph, chosen)

    def test_empty_graph_with_vertices(self):
        graph = Graph()
        for v in range(4):
            graph.add_vertex(v)
        self.assertEqual(EdgeDominatingSet(graph).run(), [])

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            EdgeDominatingSet(graph).run()


if __name__ == "__main__":
    unittest.main()
