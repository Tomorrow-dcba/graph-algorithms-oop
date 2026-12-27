#DMP算法（尝试构造平面嵌入）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.planar.dmp import DMP


class DMPTest(unittest.TestCase):
    def assert_embedding(self, graph, faces):
        edges = {frozenset((u, v)) for u, v, weight in graph.edges()}
        counts = {}
        for face in faces:
            self.assertGreaterEqual(len(face), 3)
            self.assertEqual(len(face), len(set(face)))
            for i in range(len(face)):
                u = face[i]
                v = face[(i + 1) % len(face)]
                self.assertTrue(graph.has_edge(u, v))
                key = frozenset((u, v))
                counts[key] = counts.get(key, 0) + 1
        self.assertEqual(set(counts), edges)
        for count in counts.values():
            self.assertEqual(count, 2)
        self.assertEqual(len(graph) - len(edges) + len(faces), 2)

    def build(self, edges):
        graph = Graph()
        for u, v in edges:
            graph.add_edge(u, v)
        return graph

    def test_cycle(self):
        graph = self.build([(i, (i + 1) % 5) for i in range(5)])
        faces = DMP(graph).run()
        self.assertEqual(len(faces), 2)
        self.assert_embedding(graph, faces)

    def test_triangle(self):
        graph = self.build([(0, 1), (1, 2), (2, 0)])
        faces = DMP(graph).run()
        self.assertEqual(len(faces), 2)
        self.assert_embedding(graph, faces)

    def test_k4(self):
        graph = self.build([(i, j) for i in range(4) for j in range(i + 1, 4)])
        faces = DMP(graph).run()
        self.assertEqual(len(faces), 4)
        self.assert_embedding(graph, faces)

    def test_k23(self):
        graph = self.build([(u, v) for u in (0, 1) for v in (2, 3, 4)])
        faces = DMP(graph).run()
        self.assertEqual(len(faces), 3)
        self.assert_embedding(graph, faces)

    def test_cycle_with_chord(self):
        graph = self.build([(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)])
        faces = DMP(graph).run()
        self.assertEqual(len(faces), 3)
        self.assert_embedding(graph, faces)

    def test_wheel(self):
        graph = self.build([
            (0, 1), (1, 2), (2, 3), (3, 0),
            (4, 0), (4, 1), (4, 2), (4, 3),
        ])
        faces = DMP(graph).run()
        self.assertEqual(len(faces), 5)
        self.assert_embedding(graph, faces)

    def test_grid(self):
        graph = Graph()
        for row in range(3):
            for col in range(3):
                if row + 1 < 3:
                    graph.add_edge(row * 3 + col, (row + 1) * 3 + col)
                if col + 1 < 3:
                    graph.add_edge(row * 3 + col, row * 3 + col + 1)
        faces = DMP(graph).run()
        self.assert_embedding(graph, faces)

    def test_stacked_triangulation(self):
        graph = self.build([(i, j) for i in range(4) for j in range(i + 1, 4)])
        faces = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
        for v in range(4, 10):
            a, b, c = faces.pop(0)
            graph.add_edge(a, v)
            graph.add_edge(b, v)
            graph.add_edge(c, v)
            faces.append((a, b, v))
            faces.append((b, c, v))
            faces.append((c, a, v))
        result = DMP(graph).run()
        self.assert_embedding(graph, result)

    def test_weighted_graph(self):
        graph = Graph()
        for u, v in [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3)]:
            graph.add_edge(u, v, 5)
        faces = DMP(graph).run()
        self.assert_embedding(graph, faces)

    def test_k5_rejected(self):
        graph = self.build([(i, j) for i in range(5) for j in range(i + 1, 5)])
        with self.assertRaises(ValueError):
            DMP(graph).run()

    def test_k33_rejected(self):
        graph = self.build([(u, v) for u in (0, 1, 2) for v in (3, 4, 5)])
        with self.assertRaises(ValueError):
            DMP(graph).run()

    def test_k6_rejected(self):
        graph = self.build([(i, j) for i in range(6) for j in range(i + 1, 6)])
        with self.assertRaises(ValueError):
            DMP(graph).run()

    def test_k5_subdivision_rejected(self):
        edges = [(i, j) for i in range(5) for j in range(i + 1, 5) if (i, j) != (0, 1)]
        edges.append((0, 5))
        edges.append((5, 1))
        with self.assertRaises(ValueError):
            DMP(self.build(edges)).run()

    def test_k33_subdivision_rejected(self):
        edges = [(u, v) for u in (0, 1, 2) for v in (3, 4, 5) if (u, v) != (0, 3)]
        edges.append((0, 6))
        edges.append((6, 3))
        with self.assertRaises(ValueError):
            DMP(self.build(edges)).run()

    def test_path_rejected(self):
        with self.assertRaises(ValueError):
            DMP(self.build([(0, 1), (1, 2)])).run()

    def test_disconnected_rejected(self):
        with self.assertRaises(ValueError):
            DMP(self.build([(0, 1), (2, 3)])).run()

    def test_single_vertex_rejected(self):
        graph = Graph()
        graph.add_vertex(0)
        with self.assertRaises(ValueError):
            DMP(graph).run()

    def test_empty_graph(self):
        self.assertEqual(DMP(Graph()).run(), [])

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        with self.assertRaises(ValueError):
            DMP(graph).run()

    def test_self_loop_rejected(self):
        graph = Graph()
        graph.add_edge(0, 0)
        with self.assertRaises(ValueError):
            DMP(graph).run()


if __name__ == "__main__":
    unittest.main()
