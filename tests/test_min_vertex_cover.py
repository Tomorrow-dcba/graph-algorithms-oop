#计算最小点覆盖集的近似算法

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.approximation.min_vertex_cover import MinVertexCover


class MinVertexCoverTest(unittest.TestCase):
    def assert_cover(self, graph, cover):
        for u, v, weight in graph.edges():
            self.assertTrue(u in cover or v in cover)

    def test_path3(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        cover = MinVertexCover(graph).run()
        self.assertEqual(len(cover), 2)
        self.assert_cover(graph, cover)

    def test_triangle(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        cover = MinVertexCover(graph).run()
        self.assertEqual(len(cover), 2)
        self.assert_cover(graph, cover)

    def test_star(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(0, 3)
        cover = MinVertexCover(graph).run()
        self.assertIn(0, cover)
        self.assert_cover(graph, cover)

    def test_path4(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        cover = MinVertexCover(graph).run()
        self.assertEqual(len(cover), 4)
        self.assert_cover(graph, cover)

    def test_empty_graph_with_vertices(self):
        graph = Graph()
        for v in range(4):
            graph.add_vertex(v)
        self.assertEqual(MinVertexCover(graph).run(), set())

    def test_isolated_vertex(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_vertex(2)
        cover = MinVertexCover(graph).run()
        self.assertNotIn(2, cover)
        self.assert_cover(graph, cover)

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            MinVertexCover(graph).run()


if __name__ == "__main__":
    unittest.main()
