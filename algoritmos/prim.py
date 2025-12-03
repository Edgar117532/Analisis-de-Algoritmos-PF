"""
Prim - Implementación del algoritmo de Prim para MST (no dirigido, ponderado).
Genera imagen prim_mst.png en images/.

Docstrings: PEP-257
Complejidad teórica: O(E log V) con heap (E = número de aristas, V = nodos)
"""
import heapq
from typing import Dict, List, Tuple

import matplotlib.pyplot as plt
import networkx as nx

from .utils import ensure_dirs


def prim_mst(edges: List[Tuple[str, str, float]]):
    """
    Calcula el MST usando Prim y genera la imagen images/prim_mst.png.

    Args:
        edges: lista de (u, v, peso)
    Returns:
        mst_edges: lista de aristas en MST (u, v, peso)
    """
    ensure_dirs()

    if not edges:
        return []

    # Construir adyacencia
    adj: Dict[str, List[Tuple[float, str]]] = {}
    for u,v,w in edges:
        adj.setdefault(u, []).append((w, v))
        adj.setdefault(v, []).append((w, u))

    start = next(iter(adj.keys()))
    visited = set([start])
    heap = []
    for w, v in adj[start]:
        heapq.heappush(heap, (w, start, v))

    mst_edges = []
    while heap and len(visited) < len(adj):
        w, u, v = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        mst_edges.append((u, v, w))
        for w2, v2 in adj[v]:
            if v2 not in visited:
                heapq.heappush(heap, (w2, v, v2))

    # Dibujar con networkx
    G = nx.Graph()
    for u,v,w in edges:
        G.add_edge(u, v, weight=w)
    MST = nx.Graph()
    for u,v,w in mst_edges:
        MST.add_edge(u, v, weight=w)

    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(8,6))
    nx.draw(G, pos, with_labels=True, node_color='lightgray', edge_color='gray', node_size=600)
    nx.draw_networkx_edges(MST, pos, width=2.5, edge_color='red')
    edge_labels = { (u,v): f"{d['weight']}" for u,v,d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("Prim - MST")
    plt.axis('off')
    plt.savefig("images/prim_mst.png", bbox_inches="tight")
    plt.close()
    return mst_edges

if __name__ == "__main__":
    # prueba mínima (manual)
    sample = [("A","B",2),("A","C",3),("B","C",1),("B","D",4)]
    mst = prim_mst(sample)
    print("MST Prim:", mst)
