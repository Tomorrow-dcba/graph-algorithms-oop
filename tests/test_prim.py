#普里姆算法（求最小生成树）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.mst.prim import Prim


class PrimTest(unittest.TestCase):
    def build_clrs_graph(self):
        graph = Graph()
        graph.add_edge("a", "b", 4)
        graph.add_edge("a", "h", 8)
        graph.add_edge("b", "c", 8)
        graph.add_edge("b", "h", 11)
        graph.add_edge("c", "d", 7)
        graph.add_edge("c", "f", 4)
        graph.add_edge("c", "i", 2)
        graph.add_edge("d", "e", 9)
        graph.add_edge("d", "f", 14)
        graph.add_edge("e", "f", 10)
        graph.add_edge("f", "g", 2)
        graph.add_edge("g", "h", 1)
        graph.add_edge("g", "i", 6)
        graph.add_edge("h", "i", 7)
        return graph

    def test_clrs_graph(self):
        total, chosen = Prim(self.build_clrs_graph()).run()
        self.assertEqual(total, 37)
        self.assertEqual(len(chosen), 8)
        self.assertEqual(sum(weight for u, v, weight in chosen), 37)
        covered = set()
        for u, v, weight in chosen:
            covered.add(u)
            covered.add(v)
        self.assertEqual(len(covered), 9)

    def test_single_vertex(self):
        graph = Graph()
        graph.add_vertex(0)
        self.assertEqual(Prim(graph).run(), (0, []))

    def test_disconnected_graph(self):
        graph = Graph()
        graph.add_edge(0, 1, 1)
        graph.add_edge(2, 3, 2)
        with self.assertRaises(ValueError):
            Prim(graph).run()

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 1)
        with self.assertRaises(ValueError):
            Prim(graph).run()

    def test_missing_start(self):
        graph = Graph()
        graph.add_edge(0, 1, 1)
        with self.assertRaises(ValueError):
            Prim(graph).run(5)


if __name__ == "__main__":
    unittest.main()
