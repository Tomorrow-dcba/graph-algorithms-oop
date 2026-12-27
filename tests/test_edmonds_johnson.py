#埃德蒙兹-约翰逊算法（求赋权图的欧拉回路）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.euler.edmonds_johnson import EdmondsJohnson


class EdmondsJohnsonTest(unittest.TestCase):
    def assert_closed_walk(self, graph, circuit):
        self.assertGreater(len(circuit), 1)
        self.assertEqual(circuit[0], circuit[-1])
        for i in range(len(circuit) - 1):
            self.assertTrue(graph.has_edge(circuit[i], circuit[i + 1]))

    def test_single_edge(self):
        graph = Graph()
        graph.add_edge(0, 1, 5)
        circuit = EdmondsJohnson(graph).run()
        self.assertEqual(circuit, [0, 1, 0])

    def test_square_with_diagonal(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 3)
        graph.add_edge(3, 0)
        graph.add_edge(0, 2, 2)
        circuit = EdmondsJohnson(graph).run()
        self.assert_closed_walk(graph, circuit)
        self.assertEqual(len(circuit), 7)

    def test_all_even_degrees(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        circuit = EdmondsJohnson(graph).run()
        self.assert_closed_walk(graph, circuit)
        self.assertEqual(len(circuit), 4)

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            EdmondsJohnson(graph).run()

    def test_negative_weight_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1, -1)
        with self.assertRaises(ValueError):
            EdmondsJohnson(graph).run()

    def test_disconnected_graph_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(2, 3)
        with self.assertRaises(ValueError):
            EdmondsJohnson(graph).run()

    def test_empty_graph(self):
        self.assertEqual(EdmondsJohnson(Graph()).run(), [])


if __name__ == "__main__":
    unittest.main()
