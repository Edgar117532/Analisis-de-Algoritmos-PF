"""
Huffman - implementación de codificación Huffman.
Genera images/huffman_tree.png y images/huffman_freq.png

Docstrings: PEP-257
Complejidad teórica: O(n log n) donde n = número de símbolos (por usar heap)
"""

import heapq
from collections import Counter
from typing import Dict, Optional

import matplotlib.pyplot as plt
import networkx as nx

from .utils import ensure_dirs

# -----------------------------
#   CLASE DEL NODO HUFFMAN
# -----------------------------

class Node:
    """Nodo para árbol de Huffman."""
    def __init__(self, freq: int, symbol: Optional[str] = None, left=None, right=None):
        self.freq = freq
        self.symbol = symbol
        self.left = left
        self.right = right

    def is_leaf(self):
        return self.symbol is not None

    def __lt__(self, other):
        return self.freq < other.freq


# -----------------------------
#   CONSTRUCCIÓN DEL ÁRBOL
# -----------------------------

def build_huffman_tree(freqs: Dict[str, int]) -> Node:
    """Construye árbol Huffman y retorna la raíz."""
    heap = [Node(freq, symbol) for symbol, freq in freqs.items()]
    heapq.heapify(heap)

    # Caso especial: solo un símbolo en todo el texto
    if len(heap) == 1:
        only = heapq.heappop(heap)
        return Node(only.freq, None, left=only, right=None)

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        merged = Node(a.freq + b.freq, None, left=a, right=b)
        heapq.heappush(heap, merged)

    return heapq.heappop(heap)


# -----------------------------
#   CONSTRUCCIÓN DE CÓDIGOS
# -----------------------------

def build_codes(root: Node) -> Dict[str, str]:
    """Construye tabla de códigos desde la raíz."""
    codes = {}

    def dfs(node, prefix):
        if node is None:
            return
        if node.is_leaf():
            codes[node.symbol] = prefix or "0"
            return
        dfs(node.left, prefix + "0")
        dfs(node.right, prefix + "1")

    dfs(root, "")
    return codes


# -----------------------------
#   FUNCIÓN PRINCIPAL DE HUFFMAN
# -----------------------------

def huffman_from_text(text: str):
    """
    Ejecuta Huffman: calcula frecuencias, genera árbol, códigos y PNGs.
    """
    ensure_dirs()

    # 1. Frecuencias
    freqs = dict(Counter(text))

    # 2. Construcción del árbol
    root = build_huffman_tree(freqs)

    # 3. Tabla de códigos
    codes = build_codes(root)

    print("Tabla de códigos (símbolo : código):")
    for s, c in sorted(codes.items()):
        display_s = s if s != "\n" else "\\n"
        print(f"  {repr(display_s)} : {c}")

    # -----------------------------
    #   DIBUJAR ÁRBOL CON NETWORKX
    # -----------------------------

    G = nx.DiGraph()
    node_labels = {}
    counter = [0]

    def add_nodes(node):
        idx = counter[0]
        counter[0] += 1

        label = f"{node.symbol}:{node.freq}" if node.is_leaf() else f"{node.freq}"
        node_labels[idx] = label
        G.add_node(idx)

        if node.left:
            left_idx = add_nodes(node.left)
            G.add_edge(idx, left_idx, label='0')
        if node.right:
            right_idx = add_nodes(node.right)
            G.add_edge(idx, right_idx, label='1')

        return idx

    add_nodes(root)

    # -----------------------------
    #   LAYOUT SEGURO Y COMPATIBLE
    # -----------------------------
    try:
        # Intentar usar graphviz si está instalado
        from networkx.drawing.nx_agraph import graphviz_layout
        pos = graphviz_layout(G, prog="dot")
    except Exception:
        # Fallback compatible con todas las PCs
        pos = nx.spring_layout(G, seed=42)

    # Dibujar árbol
    plt.figure(figsize=(10, 6))
    nx.draw(
        G, pos,
        with_labels=True,
        labels=node_labels,
        node_color="lightyellow",
        node_size=1400
    )
    edge_labels = {(u, v): d["label"] for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.title("Árbol de Huffman")
    plt.axis("off")
    plt.savefig("images/huffman_tree.png", bbox_inches="tight")
    plt.close()

    # -----------------------------
    #   GRÁFICA DE FRECUENCIAS
    # -----------------------------

    items = sorted(freqs.items(), key=lambda x: x[1], reverse=True)
    symbols = [repr(k) for k, _ in items]
    values = [v for _, v in items]

    plt.figure(figsize=(10, 5))
    plt.bar(symbols, values)
    plt.xticks(rotation=45, ha="right")
    plt.ylabel("Frecuencia")
    plt.title("Frecuencia de símbolos")
    plt.tight_layout()
    plt.savefig("images/huffman_freq.png", bbox_inches="tight")
    plt.close()

    return freqs, codes, root

