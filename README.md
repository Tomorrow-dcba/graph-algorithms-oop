# 图算法库

这是一个面向对象实现的图算法库，基本覆盖图论课讲过的算法，包括最短路、最小生成树、欧拉迹、匹配、连通性、最大流、近似算法、边染色和平面嵌入等。每个算法单独放在一个 `.py` 文件里（所用编程语言为Python），算法统一继承 `Algorithm` 基类，输入一张图，调用 `run()` 得到结果。

库只使用 Python 标准库，不依赖第三方包。算法返回的都是普通的 `list`、`dict`、`set`、`tuple` 或 `DiGraph`，方便在测试、脚本和其他程序里直接使用。

## 运行环境

- Python 3.11（3.9 及以上版本应该都可以运行）
- 不需要安装任何第三方依赖
- 在 Windows 上可以用 `py -3.11` 启动，在 Linux/macOS 上通常用 `python3`

## 目录结构

```text
graph-algorithms-oop/
├── graphalgo/
│   ├── core/             graph.py, bipartite.py, union_find.py, algorithm.py
│   ├── traversal/        dfs.py, bfs.py, dfscv.py, dfsbpt.py, dfsblk.py
│   ├── shortest_path/    dijkstra.py, bellman_ford.py, dag_shortest_path.py,
│   │                     floyd_warshall.py, johnson.py
│   ├── mst/              prim.py, kruskal.py
│   ├── euler/            fleury.py, hierholzer.py, edmonds_johnson.py
│   ├── matching/         hungarian.py, hopcroft_karp.py, blossom.py
│   ├── connectivity/     tarjan.py, strong_orientation.py
│   ├── flow/             ford_fulkerson.py
│   ├── approximation/    tsp_nearest_neighbor.py, christofides.py,
│   │                     min_edge_cover.py, edge_dominating_set.py,
│   │                     max_independent_set.py, min_vertex_cover.py,
│   │                     min_dominating_set.py, greedy_coloring.py
│   ├── coloring/         mishra_gries.py, dcec.py
│   └── planar/           dmp.py
├── tests/                test_graph.py 以及每个算法对应的 test_*.py
├── run_tests.py
├── README.md
└── .gitignore
```

`graphalgo` 下的每个子目录都有一个 `__init__.py`，把本目录的算法类导出。算法之间互不注册、互不依赖中央列表，因此新增或删除一个算法只需要动对应的文件和目录下的 `__init__.py`。

## 快速开始

这里的代码并非正式测试，只是用于判断代码是否能正常使用，以及作为使用示例。

```python
from graphalgo import Graph
from graphalgo.shortest_path.dijkstra import Dijkstra

graph = Graph()
graph.add_edge("A", "B", 4)
graph.add_edge("A", "C", 1)
graph.add_edge("C", "B", 2)

distance, parent = Dijkstra(graph).run("A")
print(distance["B"])   # 3
print(parent["B"])     # C
```

再比如最小生成树：

```python
from graphalgo.mst.kruskal import Kruskal

total, tree = Kruskal(graph).run()
print(total)
print(tree)
```

二分图匹配需要先建立 `BipartiteGraph`，左右两边的顶点分开给出：

```python
from graphalgo import BipartiteGraph
from graphalgo.matching.hopcroft_karp import HopcroftKarp

graph = BipartiteGraph(["u1", "u2"], ["v1", "v2"])
graph.add_edge("u1", "v1")
graph.add_edge("u1", "v2")
graph.add_edge("u2", "v2")

matching = HopcroftKarp(graph).run()
print(matching)   # {"u1": "v1", "u2": "v2"} 或另一组同样大小的匹配
```

所有算法的调用方式都是“先构造算法对象，再调用 `run()`”：

```python
result = SomeAlgorithm(graph).run(...)
```

绝大多数算法不会修改传入的图。少数需要反复删边的算法（例如 Fleury、Hierholzer）会先复制一张图再操作。

## 核心数据结构

### Graph

`Graph` 表示无向、带权的简单图。

- 顶点可以是任意可哈希对象，例如整数、字符串、元组。
- 边权默认为 `1`，可以通过 `add_edge(u, v, weight)` 指定。
- 无向边在内部只保存一次，`edges()` 返回 `(u, v, weight)`。
- 如果重复添加同一条边，会更新它的权重，不会产生重边。
- 常用方法：`add_vertex`、`add_edge`、`remove_edge`、`vertices`、`neighbors`、`edges`、`has_edge`、`weight`、`degree`、`copy`。

```python
graph = Graph()
graph.add_edge(0, 1, 3)
graph.add_vertex(2)

list(graph.vertices())   # [0, 1, 2]
list(graph.neighbors(0)) # [1]
list(graph.edges())      # [(0, 1, 3)]
graph.degree(0)          # 1
```

### DiGraph

`DiGraph` 表示有向、带权的图。除了 `neighbors` 之外，还提供 `predecessors`、`out_degree`、`in_degree` 和 `reverse()`。`edges()` 返回的是有向边 `(u, v, weight)`。

### BipartiteGraph

`BipartiteGraph(left, right)` 继承自 `Graph`，构造时分别给出左部顶点和右部顶点。`add_edge` 会自动把边规范成“左部到右部”的方向；如果两个端点在同一侧，会抛出 `ValueError`。匈牙利算法、Hopcroft-Karp 和 DCEC 都要求传入这种类型。

### Algorithm

所有算法都继承 `graphalgo.core.algorithm.Algorithm`。子类在构造函数中保存图，在 `run` 中完成计算。基类的 `run` 只会抛出 `NotImplementedError`。

## 算法清单

下面列出课堂中讲过的 32 个算法。“首行注释”就是对应 `.py` 文件的第一行，也是算法的中文说明。

### 遍历

| 首行注释 | 文件 | 返回 |
| --- | --- | --- |
| DFS算法（深度优先搜索） | `traversal/dfs.py` | 从起点出发的访问顺序列表 |
| BFS算法（广度优先搜索） | `traversal/bfs.py` | `(访问顺序, 距离字典)`，距离按边数计算 |
| DFSCV算法（判断是否为割点） | `traversal/dfscv.py` | 割点集合 |
| DFSBpt算法（判断是否为二分图） | `traversal/dfsbpt.py` | `(bool, 染色字典或 None)` |
| DFSBlk算法（找块） | `traversal/dfsblk.py` | 块列表，每个块是边的列表 |

DFSCV、DFSBpt、DFSBlk 只接受无向图；DFS 和 BFS 对有向图、无向图都可以用。DFSBpt 在图为二分图时返回 `True` 和一份二染色，否则返回 `(False, None)`。

### 最短路

| 首行注释 | 文件 | 返回 |
| --- | --- | --- |
| 迪杰斯特拉算法（单源最短路） | `shortest_path/dijkstra.py` | `(dist, parent)` |
| Bellman-Ford算法（单源最短路，含Initialize-Single-Source和Relax） | `shortest_path/bellman_ford.py` | `(dist, parent, 无负环标志)` |
| Dag-Shortest-Path算法（单源最短路） | `shortest_path/dag_shortest_path.py` | `(dist, parent)` |
| Floyd-Warshall算法（多源最短路） | `shortest_path/floyd_warshall.py` | `(二维 dist 字典, 负环标志)` |
| Johnson算法（多源最短路） | `shortest_path/johnson.py` | `(全源 dist, 负环标志)` |

- `dist` 是“顶点到距离”的字典，不可达时距离为 `float("inf")`。
- `parent` 可以用来回溯路径：从终点不断取 `parent`，直到起点。
- Dijkstra 遇到负权边会直接抛出 `ValueError`。
- Bellman-Ford 的第三个返回值 `True` 表示没有负环，`False` 表示存在从源点可达的负环；有负环时 `dist` 中对应距离已经不可信。
- Dag-Shortest-Path 要求有向无环图；如果图中有环会抛出 `ValueError`。
- Floyd-Warshall 的负环标志 `True` 表示存在负环。
- Johnson 在存在负环时返回 `(None, True)`，否则返回全源距离和 `False`。

### 最小生成树

| 首行注释 | 文件 | 返回 |
| --- | --- | --- |
| 普里姆算法（求最小生成树） | `mst/prim.py` | `(总权重, 边列表)` |
| 克拉斯克尔算法（求最小生成树） | `mst/kruskal.py` | `(总权重, 边列表)` |

Prim 要求无向连通图，默认从第一个顶点开始，也可以传入 `start`；图不连通时会抛出 `ValueError`。Kruskal 允许不连通图，此时返回的是最小生成森林。空图的 Prim 返回 `(0, [])`。

### 欧拉迹

| 首行注释 | 文件 | 返回 |
| --- | --- | --- |
| 弗勒里算法（找欧拉迹） | `euler/fleury.py` | 顶点序列 |
| 希尔霍尔策算法（找欧拉迹） | `euler/hierholzer.py` | 顶点序列 |
| 埃德蒙兹-约翰逊算法（求赋权图的欧拉回路） | `euler/edmonds_johnson.py` | 顶点序列 |

Fleury 只处理无向图。Hierholzer 同时支持无向图和有向图：无向图要求 0 个或 2 个奇度顶点，有向图要求每个顶点的入度等于出度。两者都返回一条经过所有边的顶点序列；没有欧拉迹时抛出 `ValueError`，空图返回 `[]`。

Edmonds-Johnson 处理非空、连通、边权非负的无向图。它先找出所有奇度顶点，用最短路和最小权完美匹配把它们两两配对，把最短路径上的边复制一份，再在新多重图上求欧拉回路。返回值是顶点序列，可能重复经过某些顶点，长度等于原边数加复制边数再加一。

### 匹配

| 首行注释 | 文件 | 返回 |
| --- | --- | --- |
| 匈牙利算法（二分图匹配，其中包含了DFSAP算法） | `matching/hungarian.py` | `{左部顶点: 右部顶点}` |
| 霍普克罗夫特-卡普算法（二分图匹配，含HKInit,HKBFS,HKPaths，其中HKPaths未展示） | `matching/hopcroft_karp.py` | `{左部顶点: 右部顶点}` |
| 花算法（一般图匹配，无现成实现） | `matching/blossom.py` | 同时包含两个方向的匹配字典 |

匈牙利算法和 Hopcroft-Karp 只接受 `BipartiteGraph`，返回最大匹配。花算法处理一般无向图，为了查询方便，每一对匹配 `u-v` 会同时写入 `u -> v` 和 `v -> u`，因此匹配边数等于字典长度的一半。只关心匹配对时，可以这样取：

```python
matching = Blossom(graph).run()
pairs = []
seen = set()
for u, v in matching.items():
    key = frozenset((u, v))
    if key not in seen:
        seen.add(key)
        pairs.append((u, v))
```

### 连通性

| 首行注释 | 文件 | 返回 |
| --- | --- | --- |
| 计算强连通定向的算法 | `connectivity/strong_orientation.py` | 强连通的 `DiGraph` |
| 塔尔真强连通分支算法（含DFSSCC算法） | `connectivity/tarjan.py` | 强连通分量列表 |

`strong_orientation.py` 的算法是强连通定向：输入一张连通、无桥的无向图，给每条边确定方向，使得到的有向图强连通（即书上的算法7.1）。如果图不连通或有桥，则不存在这样的定向，算法会抛出 `ValueError`。强连通分量分解则在 `tarjan.py` 中，输入有向图，返回若干个顶点列表。

### 最大流

| 首行注释 | 文件 | 返回 |
| --- | --- | --- |
| 福特-法尔克森算法（计算最大流） | `flow/ford_fulkerson.py` | `(最大流量, 正流量字典)` |

输入必须是有向图，边权表示容量，容量不能为负。`run(source, sink)` 用 BFS 在剩余网络里找增广路，属于 Ford-Fulkerson 的 Edmonds-Karp 实现。返回的流字典只包含流量大于 0 的边，键是 `(u, v)`。反向边和反平行边都在剩余网络的相关计算中处理了。

### 近似算法与集合算法

| 首行注释 | 文件 | 返回 |
| --- | --- | --- |
| 求哈密尔顿圈的最近邻点算法（近似算法） | `approximation/tsp_nearest_neighbor.py` | `(tour, 总长度)` |
| 克里斯托菲德斯-谢尔久科夫算法（求哈密尔顿圈的近似算法） | `approximation/christofides.py` | `(tour, 总长度)` |
| 计算最小边覆盖集的算法 | `approximation/min_edge_cover.py` | 边列表 |
| 计算最小边支配集（即极大边独立集）的近似算法 | `approximation/edge_dominating_set.py` | 边列表 |
| 计算最大点独立集的近似算法 | `approximation/max_independent_set.py` | 顶点集合 |
| 计算最小点覆盖集的近似算法 | `approximation/min_vertex_cover.py` | 顶点集合 |
| 计算最小点支配集的近似算法 | `approximation/min_dominating_set.py` | 顶点集合 |
| 计算正常Chi点染色的近似算法 | `approximation/greedy_coloring.py` | `{顶点: 颜色}` |

TSP 的两个算法都要求无向完全图，边权非负。最近邻算法从任意起点出发，每次走到最近的未访问顶点，最后回到起点。Christofides 先求最小生成树，再对奇度顶点做最小权完美匹配，把匹配边加入生成树后求欧拉回路，最后跳过重复顶点得到哈密尔顿圈；边权满足三角不等式时，结果不超过最优解的 1.5 倍。两个算法的 `tour` 都回到起点，单顶点图返回 `[v, v]` 和 `0`，空图返回 `[]` 和 `0`。

最小边覆盖是精确算法：先用花算法求最大匹配，再为每个未覆盖顶点补一条关联边。其余集合算法采用讲义中的贪心策略：

- 边支配集：贪心取极大匹配，匹配本身就是一个边支配集。
- 最大点独立集：每次选剩余图中度数最小的顶点，删掉它和它的邻居。
- 最小点覆盖：取极大匹配的所有端点。
- 最小点支配集：每次选剩余图中度数最大的顶点，删掉它和它的邻居。
- 点染色：按度数从大到小排序，依次给每个顶点选一个未在邻居中出现的颜色。

这些贪心算法不保证最优，但实现简单，符合近似要求。

### 边染色

| 首行注释 | 文件 | 返回 |
| --- | --- | --- |
| 米什拉-格赖斯算法 | `coloring/mishra_gries.py` | `{(u, v): 颜色}` |
| DCEC算法（找二分图正常delta边颜色的分治算法，含MDMatching算法，EulerPartition算法） | `coloring/dcec.py` | `{(u, v): 颜色}` |

两个算法都只接受无向简单图，颜色从 `1` 开始编号。Mishra-Gries 是一般图的 `Δ+1` 边染色算法，通过构造极大扇、翻转交替路来逐步给边染色。DCEC 只接受 `BipartiteGraph`，用最大度匹配、欧拉分解和分治把二分图的边染成 `Δ` 种颜色。

### 平面嵌入

| 首行注释 | 文件 | 返回 |
| --- | --- | --- |
| DMP算法（尝试构造平面嵌入） | `planar/dmp.py` | 面列表，每个面是按边界顺序排列的顶点列表 |

DMP 按讲义算法 10.1 实现，输入必须是**二阶连通**（2-connected）的简单无向图。它从任意一个圈开始，维护当前子图的面；每一轮找出所有 H-片段（桥），检查片段的固定点是否都落在同一个面上，然后选一个可选面最少的片段，把片段中的一条路径嵌入该面并分裂面。如果某个片段没有任何可选面，就判定图不可平面并抛出 `ValueError`。

空图返回 `[]`。除空图外，非 2-连通图（包括只有一个顶点的图、树、不连通图）会抛出 `ValueError`，因为 DMP 的初始圈和面结构要求图是 2-连通的；这里没有做块分解，也没有把桥图单独嵌入。

## 测试

在项目根目录执行：

```bash
py -3.11 run_tests.py
```

或者直接用 unittest：

```bash
py -3.11 -m unittest discover -s tests -p "test_*.py" -v
```

只跑某一个算法：

```bash
py -3.11 -m unittest discover -s tests -p "test_dijkstra.py" -v
```

`tests` 下每个算法都有独立的测试文件，另外 `test_graph.py` 覆盖图结构本身。测试覆盖了典型小图、边界输入、错误输入，以及对结果性质的检查（匹配是否合法、染色是否正常、生成树是否连通、平面嵌入是否满足欧拉公式等）。

## 增加或删除一个算法

这一部分我是写给开发者（我自己）看的。但是展示这一部分也有利于观看者了解搭建思路，所以我最后没有删除。

新增一个算法时：

1. 在合适的分类目录下新建 `.py` 文件，文件名用英文。
2. 第一行写 `#算法名`，也就是算法的中文说明；除此之外不写注释。
3. 定义一个继承 `Algorithm` 的类，构造函数保存图，`run()` 返回普通容器。
4. 在分类目录的 `__init__.py` 中导入并加入 `__all__`（如果希望从包级别导入）。
5. 在 `tests` 下增加 `test_<文件名>.py`，写对应的 unittest 用例。

删除一个算法时，删掉算法文件、`__init__.py` 中的导入和测试文件即可。`run_tests.py` 使用 unittest 自动发现测试，不需要维护算法注册表。

## 实现约定

- 只使用标准库：`unittest`、`heapq`、`collections`、`sys` 等。
- 每个算法一个文件，算法类名和文件名都使用英文；首行注释是唯一的注释。
- 顶点是任意可哈希对象；遍历顺序取决于插入顺序。
- 无向图的边只保存一次，`neighbors` 同时包含两个方向。
- 算法只在输入不满足要求时抛出 `ValueError`，不静默返回错误结果。
- 返回的容器都是普通 Python 对象，不依赖库内自定义结果类。
- 复杂度按当前实现估算，重点是正确和清晰，不追求每个算法都达到理论最优实现。

## 限制

- DMP 只处理 2-连通简单无向图，非 2-连通图没有做块分解，会直接拒绝。
- Christofides 和 Edmonds-Johnson 中的最小权完美匹配使用状态压缩 DP，时间复杂度与奇度顶点数的指数相关；课程规模的小图没有问题，大图会变慢。
- Blossom 返回的字典同时包含匹配的两个方向，计算匹配边数时需要除以 2。
- MinEdgeCover 是精确算法，依赖 Blossom 求最大匹配；其余集合算法是贪心近似（实际上都是按《图论与算法》这本书来的，有问题时翻书即可）。
- 图中的自环、重边会影响部分算法的前提条件。
