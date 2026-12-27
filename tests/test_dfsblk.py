#DFSBlk算法（找块）

import unittest

from graphalgo import Graph, DiGraph
from graphalgo.traversal.dfsblk import DFSBlk


class DFSBlkTest(unittest.TestCase):
    def test_single_edge(self):
        graph = Graph()
        graph.add_edge(0, 1)
        blocks = DFSBlk(graph).run()
        self.assertEqual(len(blocks), 1)
        self.assertEqual(len(blocks[0]), 1)

    def test_triangle_with_tail(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        graph.add_edge(1, 3)
        blocks = DFSBlk(graph).run()
        self.assertEqual(len(blocks), 2)
        sizes = sorted(len(block) for block in blocks)
        self.assertEqual(sizes, [1, 3])

    def test_two_triangles_share_vertex(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(2, 0)
        graph.add_edge(0, 3)
        graph.add_edge(3, 4)
        graph.add_edge(4, 0)
        blocks = DFSBlk(graph).run()
        self.assertEqual(len(blocks), 2)
        self.assertTrue(all(len(block) == 3 for block in blocks))

    def test_tree_edges_are_separate_blocks(self):
        graph = Graph()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(1, 3)
        blocks = DFSBlk(graph).run()
        self.assertEqual(len(blocks), 3)
        self.assertTrue(all(len(block) == 1 for block in blocks))

    def test_directed_graph_rejected(self):
        graph = DiGraph()
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            DFSBlk(graph).run()


if __name__ == "__main__":
    unittest.main()
