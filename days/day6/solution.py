from dataclasses import dataclass
from collections import deque

type NodeID = int

@dataclass
class Graph:
    nodes: set[NodeID]
    edges: dict[NodeID, list[NodeID]]

    def add_edge(self, n1: NodeID, n2: NodeID):
        self.nodes.add(n1)
        self.nodes.add(n2)

        if n1 not in self.edges:
            self.edges[n1] = []
        if n2 not in self.edges:
            self.edges[n2] = []

        self.edges[n1].append(n2)
        self.edges[n2].append(n1)

    def get_shortest_path(self, n1: NodeID, n2: NodeID) -> list[NodeID]:
        q = deque([
            # node id, path accumulator
            (n1, [n1]),
        ])
        seen = set()

        while q:
            n_id, path = q.popleft()

            if n_id in seen:
                continue

            if n_id == n2:
                return path

            seen.add(n_id)
            
            for n_to in self.edges[n_id]:
                upd_path = path.copy()
                upd_path.append(n_to)
                q.append((n_to, upd_path))

        return []


def get_mid(l: list):
    assert len(l) % 2 == 1
    return l[(len(l)-1)//2]


with open("./data.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

G = Graph(nodes=set(), edges={})

for l in lines:
    from_node, to_nodes = l.split("-", 1)
    for to_node in to_nodes.split(","):
        G.add_edge(int(from_node), int(to_node))

# corners of a "sqare" graph are nodes with two edges
corners: list[NodeID] = [
    idx 
    for idx, t in G.edges.items() 
    if len(t) == 2
]

# paths from arbitrary corner to ones
c_from = corners[0]
paths = []
for c_to in corners[1:]:
    paths.append(G.get_shortest_path(c_from, c_to))

# path to a diagonal is the first
paths.sort(key=lambda x: len(x), reverse=True)

# side1 and side2 are parallel
side1 = G.get_shortest_path(
    paths[0][-1],
    paths[1][-1],
)
side2 = paths[2]


# shortest path from centers of parallel sides of the
# sqare should cross the center of the sqare
center_line = G.get_shortest_path(
    get_mid(side1),
    get_mid(side2),
)

print(center_line, get_mid(center_line))
