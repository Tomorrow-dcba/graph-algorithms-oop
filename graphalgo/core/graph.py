from abc import ABC, abstractmethod


class AbstractGraph(ABC):
    @abstractmethod
    def add_vertex(self, v):
        raise NotImplementedError

    @abstractmethod
    def add_edge(self, u, v, weight=1):
        raise NotImplementedError

    @abstractmethod
    def vertices(self):
        raise NotImplementedError

    @abstractmethod
    def neighbors(self, u):
        raise NotImplementedError

    @abstractmethod
    def edges(self):
        raise NotImplementedError

    @abstractmethod
    def has_edge(self, u, v):
        raise NotImplementedError

    @abstractmethod
    def weight(self, u, v):
        raise NotImplementedError


class Graph(AbstractGraph):
    directed = False

    def __init__(self):
        self._adj = {}
        self._edges = []

    def add_vertex(self, v):
        if v not in self._adj:
            self._adj[v] = {}

    def add_edge(self, u, v, weight=1):
        self.add_vertex(u)
        self.add_vertex(v)
        if v in self._adj[u]:
            self._adj[u][v] = weight
            self._adj[v][u] = weight
            for i, (a, b, old) in enumerate(self._edges):
                if (a == u and b == v) or (a == v and b == u):
                    self._edges[i] = (a, b, weight)
                    break
            return
        self._adj[u][v] = weight
        self._adj[v][u] = weight
        self._edges.append((u, v, weight))

    def remove_edge(self, u, v):
        if u not in self._adj or v not in self._adj[u]:
            raise KeyError((u, v))
        if u == v:
            del self._adj[u][u]
        else:
            del self._adj[u][v]
            del self._adj[v][u]
        for i, (a, b, old) in enumerate(self._edges):
            if (a == u and b == v) or (a == v and b == u):
                del self._edges[i]
                break

    def vertices(self):
        return self._adj.keys()

    def neighbors(self, u):
        return self._adj[u].keys()

    def edges(self):
        return iter(self._edges)

    def has_edge(self, u, v):
        return u in self._adj and v in self._adj[u]

    def weight(self, u, v):
        return self._adj[u][v]

    def degree(self, u):
        return len(self._adj[u])

    def copy(self):
        other = Graph()
        for v in self._adj:
            other.add_vertex(v)
        for u, v, w in self._edges:
            other.add_edge(u, v, w)
        return other

    def __contains__(self, v):
        return v in self._adj

    def __len__(self):
        return len(self._adj)


class DiGraph(AbstractGraph):
    directed = True

    def __init__(self):
        self._adj = {}
        self._pred = {}
        self._edges = []

    def add_vertex(self, v):
        if v not in self._adj:
            self._adj[v] = {}
            self._pred[v] = {}

    def add_edge(self, u, v, weight=1):
        self.add_vertex(u)
        self.add_vertex(v)
        if v in self._adj[u]:
            self._adj[u][v] = weight
            self._pred[v][u] = weight
            for i, (a, b, old) in enumerate(self._edges):
                if a == u and b == v:
                    self._edges[i] = (u, v, weight)
                    break
            return
        self._adj[u][v] = weight
        self._pred[v][u] = weight
        self._edges.append((u, v, weight))

    def remove_edge(self, u, v):
        if u not in self._adj or v not in self._adj[u]:
            raise KeyError((u, v))
        del self._adj[u][v]
        del self._pred[v][u]
        for i, (a, b, old) in enumerate(self._edges):
            if a == u and b == v:
                del self._edges[i]
                break

    def vertices(self):
        return self._adj.keys()

    def neighbors(self, u):
        return self._adj[u].keys()

    def predecessors(self, u):
        return self._pred[u].keys()

    def edges(self):
        return iter(self._edges)

    def has_edge(self, u, v):
        return u in self._adj and v in self._adj[u]

    def weight(self, u, v):
        return self._adj[u][v]

    def out_degree(self, u):
        return len(self._adj[u])

    def in_degree(self, u):
        return len(self._pred[u])

    def degree(self, u):
        return len(self._adj[u])

    def reverse(self):
        other = DiGraph()
        for v in self._adj:
            other.add_vertex(v)
        for u, v, w in self._edges:
            other.add_edge(v, u, w)
        return other

    def copy(self):
        other = DiGraph()
        for v in self._adj:
            other.add_vertex(v)
        for u, v, w in self._edges:
            other.add_edge(u, v, w)
        return other

    def __contains__(self, v):
        return v in self._adj

    def __len__(self):
        return len(self._adj)
