#DMP算法（尝试构造平面嵌入）

import sys
from collections import deque

from ..core.algorithm import Algorithm


class _Bridge:
    def __init__(self, edges, attachments):
        self.edges = edges
        self.attachments = attachments


class DMP(Algorithm):
    def __init__(self, graph):
        self.graph = graph

    def run(self):
        if self.graph.directed:
            raise ValueError("graph must be undirected")
        for v in self.graph.vertices():
            if self.graph.has_edge(v, v):
                raise ValueError("graph must be simple")
        vertices = list(self.graph.vertices())
        if not vertices:
            return []
        if len(vertices) < 3:
            raise ValueError("graph must be 2-connected")
        self._check_connected(vertices)
        self._check_no_cut_vertex(vertices)
        cycle = self._initial_cycle()
        embedded = set()
        for index, u in enumerate(cycle):
            v = cycle[(index + 1) % len(cycle)]
            embedded.add(frozenset((u, v)))
        faces = [list(cycle), list(reversed(cycle))]
        in_h = set(cycle)
        total = len(list(self.graph.edges()))
        while len(embedded) < total:
            bridges = self._bridges(embedded, in_h)
            choice = None
            for bridge in bridges:
                admissible = [face for face in faces if all(v in face for v in bridge.attachments)]
                if not admissible:
                    raise ValueError("graph is not planar")
                if choice is None or len(admissible) < len(choice[1]):
                    choice = (bridge, admissible)
            bridge, admissible = choice
            face = admissible[0]
            path = self._bridge_path(bridge, in_h)
            for index in range(len(path) - 1):
                embedded.add(frozenset((path[index], path[index + 1])))
            in_h.update(path)
            faces.remove(face)
            faces.extend(self._split_face(face, path))
        return faces

    def _check_connected(self, vertices):
        seen = {vertices[0]}
        stack = [vertices[0]]
        while stack:
            u = stack.pop()
            for v in self.graph.neighbors(u):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) != len(vertices):
            raise ValueError("graph must be 2-connected")

    def _check_no_cut_vertex(self, vertices):
        sys.setrecursionlimit(max(sys.getrecursionlimit(), len(vertices) * 2 + 100))
        discovered = {}
        low = {}
        parent = {}
        time = 0
        root = vertices[0]

        def visit(u):
            nonlocal time
            time += 1
            discovered[u] = time
            low[u] = time
            children = 0
            for v in self.graph.neighbors(u):
                if v not in discovered:
                    parent[v] = u
                    children += 1
                    visit(v)
                    low[u] = min(low[u], low[v])
                    if u == root:
                        if children > 1:
                            raise ValueError("graph must be 2-connected")
                    elif low[v] >= discovered[u]:
                        raise ValueError("graph must be 2-connected")
                elif v != parent.get(u):
                    low[u] = min(low[u], discovered[v])

        visit(root)

    def _initial_cycle(self):
        start = next(iter(self.graph.vertices()))
        parent = {start: None}
        depth = {start: 0}
        stack = [(start, iter(self.graph.neighbors(start)))]
        while stack:
            u, iterator = stack[-1]
            advanced = False
            for v in iterator:
                if v == parent[u]:
                    continue
                if v in depth:
                    path = []
                    current = u
                    while current != v:
                        path.append(current)
                        current = parent[current]
                    path.append(v)
                    path.reverse()
                    return path
                parent[v] = u
                depth[v] = depth[u] + 1
                stack.append((v, iter(self.graph.neighbors(v))))
                advanced = True
                break
            if not advanced:
                stack.pop()
        raise ValueError("graph must be 2-connected")

    def _bridges(self, embedded, in_h):
        unembedded = []
        for u, v, weight in self.graph.edges():
            key = frozenset((u, v))
            if key not in embedded:
                unembedded.append(key)
        bridges = []
        outside = set(self.graph.vertices()) - in_h
        adjacency = {v: [] for v in outside}
        for key in unembedded:
            u, v = tuple(key)
            if u in in_h and v in in_h:
                bridges.append(_Bridge({key}, {u, v}))
            elif u in outside and v in outside:
                adjacency[u].append(v)
                adjacency[v].append(u)
        seen = set()
        for start in outside:
            if start in seen:
                continue
            component = set()
            stack = [start]
            while stack:
                u = stack.pop()
                if u in component:
                    continue
                component.add(u)
                for v in adjacency[u]:
                    if v not in component:
                        stack.append(v)
            seen |= component
            edges = set()
            attachments = set()
            for key in unembedded:
                u, v = tuple(key)
                if u in component and v in component:
                    edges.add(key)
                elif u in component and v in in_h:
                    edges.add(key)
                    attachments.add(v)
                elif v in component and u in in_h:
                    edges.add(key)
                    attachments.add(u)
            if edges:
                if len(attachments) < 2:
                    raise ValueError("graph must be 2-connected")
                bridges.append(_Bridge(edges, attachments))
        return bridges

    def _bridge_path(self, bridge, in_h):
        attachments = list(bridge.attachments)
        start = attachments[0]
        targets = set(attachments[1:])
        adjacency = {}
        for key in bridge.edges:
            u, v = tuple(key)
            adjacency.setdefault(u, []).append(v)
            adjacency.setdefault(v, []).append(u)
        parent = {start: None}
        queue = deque([start])
        target = None
        while queue and target is None:
            u = queue.popleft()
            for v in adjacency.get(u, []):
                if v in parent:
                    continue
                if v in in_h:
                    if v in targets:
                        parent[v] = u
                        target = v
                        break
                    continue
                parent[v] = u
                queue.append(v)
        if target is None:
            raise ValueError("graph is not planar")
        path = []
        current = target
        while current is not None:
            path.append(current)
            current = parent[current]
        path.reverse()
        return path

    def _split_face(self, face, path):
        a = path[0]
        b = path[-1]
        ia = face.index(a)
        ib = face.index(b)
        if ia <= ib:
            first = face[ia:ib + 1]
            second = face[ib:] + face[:ia + 1]
        else:
            first = face[ia:] + face[:ib + 1]
            second = face[ib:ia + 1]
        one = first + path[-2:0:-1]
        two = second + path[1:-1]
        return [one, two]
