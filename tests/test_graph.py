import unittest

from graphalgo import Graph, DiGraph, BipartiteGraph


class GraphTest(unittest.TestCase):
    def test_undirected_edge_is_symmetric(self):
        graph = Graph()
        graph.add_edge("a", "b", 3)
        self.assertIn("b", graph.neighbors("a"))
        self.assertIn("a", graph.neighbors("b"))
        self.assertEqual(graph.weight("a", "b"), 3)
        self.assertEqual(graph.weight("b", "a"), 3)
        self.assertEqual(len(list(graph.edges())), 1)

    def test_update_weight(self):
        graph = Graph()
        graph.add_edge(0, 1, 2)
        graph.add_edge(1, 0, 5)
        self.assertEqual(graph.weight(0, 1), 5)
        self.assertEqual(len(list(graph.edges())), 1)

    def test_remove_edge(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.remove_edge(1, 0)
        self.assertFalse(graph.has_edge(0, 1))
        self.assertEqual(len(list(graph.edges())), 1)

    def test_copy_is_independent(self):
        graph = Graph()
        graph.add_edge(0, 1)
        other = graph.copy()
        other.add_edge(1, 2)
        self.assertNotIn(2, graph)
        self.assertIn(2, other)

    def test_directed_edges(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 4)
        self.assertIn(1, graph.neighbors(0))
        self.assertNotIn(0, graph.neighbors(1))
        self.assertIn(0, graph.predecessors(1))
        self.assertEqual(graph.in_degree(1), 1)
        self.assertEqual(graph.out_degree(0), 1)

    def test_reverse_directed_graph(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 2)
        graph.add_edge(1, 2, 3)
        reverse = graph.reverse()
        self.assertTrue(reverse.has_edge(1, 0))
        self.assertTrue(reverse.has_edge(2, 1))
        self.assertEqual(reverse.weight(2, 1), 3)

    def test_bipartite_rejects_same_part_edges(self):
        graph = BipartiteGraph(["a", "b"], [1, 2])
        graph.add_edge(1, "a")
        self.assertTrue(graph.has_edge("a", 1))
        with self.assertRaises(ValueError):
            graph.add_edge("a", "b")
        with self.assertRaises(ValueError):
            graph.add_edge(1, 2)


if __name__ == "__main__":
    unittest.main()
