"""
Dijkstra - implementación del algoritmo de Dijkstra para rutas más cortas en grafo no dirigido y ponderado.
Genera images/dijkstra_paths.png con caminos resaltados desde un origen ingresado.

Docstrings: PEP-257
Complejidad teórica: O(E log V) usando heap (E aristas, V nodos)
"""
import heapq
from typing import Dict, List, Tuple

import matplotlib.pyplot as plt
import networkx as nx

from .utils import ensure_dirs


def dijkstra(edges: List[Tuple[str, str, float]], source: str):
    """
    Ejecuta Dijkstra desde 'source'.

    Args:
        edges: lista (u, v, peso)
        source: nodo origen

    Returns:
        dist: dict nodo -> distancia mínima
        prev: dict nodo -> predecesor en ruta
    """
    ensure_dirs()
    # construir grafo
    adj: Dict[str, List[Tuple[str, float]]] = {}
    nodes = set()
    for u,v,w in edges:
        adj.setdefault(u, []).append((v,w))
        adj.setdefault(v, []).append((u,w))
        nodes.add(u); nodes.add(v)

    if source not in nodes:
        raise ValueError(f"Origen {source} no está en el grafo")

    dist = {n: float('inf') for n in nodes}
    prev = {n: None for n in nodes}
    dist[source] = 0
    heap = [(0, source)]

    while heap:
        d,u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v,w in adj.get(u, []):
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))

    return dist, prev

def reconstruct_path(prev: Dict[str, str], target: str):
    """Reconstruye la ruta desde el source (implícitamente) hasta target usando prev."""
    path = []
    cur = target
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    return list(reversed(path))

def draw_dijkstra(edges: List[Tuple[str, str, float]], source: str):
    """
    Ejecuta dijkstra y genera images/dijkstra_paths.png resaltando rutas desde 'source'.
    También imprime distancias y rutas en consola.
    """
    dist, prev = dijkstra(edges, source)

    # construir grafos para dibujar
    G = nx.Graph()
    for u,v,w in edges:
        G.add_edge(u, v, weight=w)

    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(9,7))
    nx.draw(G, pos, with_labels=True, node_color='lightgray', edge_color='gray', node_size=600)
    edge_labels = { (u,v): f"{d['weight']}" for u,v,d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    # Resaltar ruta a cada nodo desde origen
    for target in sorted(dist.keys()):
        if target == source:
            continue
        if dist[target] == float('inf'):
            continue
        path = reconstruct_path(prev, target)
        # dibujar la ruta
        path_edges = list(zip(path[:-1], path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=2.5, edge_color='green')

    plt.title(f"Dijkstra - caminos desde {source}")
    plt.axis('off')
    plt.savefig("images/dijkstra_paths.png", bbox_inches="tight")
    plt.close()

    # imprimir en consola
    print(f"Distancias desde {source}:")
    for n in sorted(dist.keys()):
        d = dist[n]
        if d == float('inf'):
            print(f"  {n}: ∞")
        else:
            print(f"  {n}: {d}")
    print("\nRutas:")
    for n in sorted(prev.keys()):
        if dist[n] == float('inf'):
            print(f"  {n}: No alcanzable")
        else:
            path = reconstruct_path(prev, n)
            print(f"  {n}: {' -> '.join(path)}")

    return dist, prev
