#福特-法尔克森算法（计算最大流）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.flow.ford_fulkerson import FordFulkerson


class FordFulkersonTest(unittest.TestCase):
    def build_clrs_network(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 16)
        graph.add_edge(0, 2, 13)
        graph.add_edge(1, 3, 12)
        graph.add_edge(2, 1, 4)
        graph.add_edge(2, 4, 14)
        graph.add_edge(3, 2, 9)
        graph.add_edge(3, 5, 20)
        graph.add_edge(4, 3, 7)
        graph.add_edge(4, 5, 4)
        return graph

    def assert_flow(self, graph, flow, value, source, sink):
        capacity = {(u, v): w for u, v, w in graph.edges()}
        for edge, amount in flow.items():
            self.assertIn(edge, capacity)
            self.assertGreaterEqual(amount, 0)
            self.assertLessEqual(amount, capacity[edge])
        balance = {v: 0 for v in graph.vertices()}
        for (u, v), amount in flow.items():
            balance[u] -= amount
            balance[v] += amount
        for v in graph.vertices():
            if v == source:
                self.assertEqual(-balance[v], value)
            elif v == sink:
                self.assertEqual(balance[v], value)
            else:
                self.assertEqual(balance[v], 0)

    def test_clrs_network(self):
        graph = self.build_clrs_network()
        value, flow = FordFulkerson(graph).run(0, 5)
        self.assertEqual(value, 23)
        self.assert_flow(graph, flow, value, 0, 5)

    def test_single_path(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 3)
        graph.add_edge(1, 2, 2)
        value, flow = FordFulkerson(graph).run(0, 2)
        self.assertEqual(value, 2)
        self.assert_flow(graph, flow, value, 0, 2)

    def test_no_path(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 5)
        graph.add_vertex(2)
        value, flow = FordFulkerson(graph).run(0, 2)
        self.assertEqual(value, 0)
        self.assertEqual(flow, {})

    def test_antiparallel_edges(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 3)
        graph.add_edge(1, 0, 2)
        graph.add_edge(1, 2, 2)
        value, flow = FordFulkerson(graph).run(0, 2)
        self.assertEqual(value, 2)
        self.assert_flow(graph, flow, value, 0, 2)

    def test_undirected_graph_rejected(self):
        graph = Graph()
        graph.add_edge(0, 1, 1)
        with self.assertRaises(ValueError):
            FordFulkerson(graph).run(0, 1)

    def test_missing_source_or_sink(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 1)
        with self.assertRaises(ValueError):
            FordFulkerson(graph).run(5, 1)
        with self.assertRaises(ValueError):
            FordFulkerson(graph).run(0, 5)

    def test_same_source_and_sink(self):
        graph = DiGraph()
        graph.add_edge(0, 1, 1)
        with self.assertRaises(ValueError):
            FordFulkerson(graph).run(0, 0)

    def test_negative_capacity_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1, -2)
        with self.assertRaises(ValueError):
            FordFulkerson(graph).run(0, 1)


if __name__ == "__main__":
    unittest.main()
