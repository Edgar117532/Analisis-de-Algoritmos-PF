"""
Kruskal - Implementación de Kruskal para MST.
Genera images/kruskal_mst.png

Docstrings: PEP-257
Complejidad teórica: O(E log E) por el ordenamiento de aristas; con DSU amortizado, union-find es casi O(1) por operación.
"""
from typing import List, Tuple

import matplotlib.pyplot as plt
import networkx as nx

from .utils import ensure_dirs


class DSU:
    """Union-Find (Disjoint Set Union) con compresión de ruta."""
    def __init__(self):
        self.parent = {}
        self.rank = {}

    def make_set(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx = self.find(x)
        ry = self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        else:
            self.parent[ry] = rx
            if self.rank[rx] == self.rank[ry]:
                self.rank[rx] += 1
        return True

def kruskal_mst(edges: List[Tuple[str, str, float]]):
    """
    Ejecuta Kruskal y guarda images/kruskal_mst.png

    Args:
        edges: lista de aristas (u, v, peso)
    Returns:
        mst_edges: lista de (u, v, peso)
    """
    ensure_dirs()
    if not edges:
        return []

    # ordenar aristas por peso
    sorted_edges = sorted(edges, key=lambda x: x[2])
    dsu = DSU()
    for u,v,_ in sorted_edges:
        dsu.make_set(u)
        dsu.make_set(v)

    mst_edges = []
    for u,v,w in sorted_edges:
        if dsu.union(u,v):
            mst_edges.append((u,v,w))
    # dibujar
    G = nx.Graph()
    for u,v,w in edges:
        G.add_edge(u, v, weight=w)
    MST = nx.Graph()
    for u,v,w in mst_edges:
        MST.add_edge(u, v, weight=w)
    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(8,6))
    nx.draw(G, pos, with_labels=True, node_color='lightgray', edge_color='gray', node_size=600)
    nx.draw_networkx_edges(MST, pos, width=2.5, edge_color='blue')
    edge_labels = { (u,v): f"{d['weight']}" for u,v,d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("Kruskal - MST")
    plt.axis('off')
    plt.savefig("images/kruskal_mst.png", bbox_inches="tight")
    plt.close()
    return mst_edges

if __name__ == "__main__":
    sample = [("A","B",1),("A","C",3),("B","C",2),("B","D",4)]
    print(kruskal_mst(sample))
