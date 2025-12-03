"""
algorithms.utils
Utilidades para leer grafos y crear carpetas.

Docstrings: PEP-257
"""
import csv
import os
from typing import List, Tuple


def ensure_dirs():
    """Crea carpetas necesarias para outputs si no existen."""
    os.makedirs("images", exist_ok=True)
    os.makedirs("docs/evidencias", exist_ok=True)
    os.makedirs("docs/resultados", exist_ok=True)

def read_graph_csv(path: str) -> List[Tuple[str, str, float]]:
    """
    Lee un grafo desde CSV con formato: nodo1,nodo2,peso

    Args:
        path: ruta al archivo CSV

    Returns:
        Lista de tuplas (u, v, peso) con peso como float

    Nota: Se asume grafo no dirigido; si existen duplicados, se conservan.
    """
    edges = []
    with open(path, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if not row:
                continue
            if len(row) < 3:
                raise ValueError(f"Fila inválida en CSV: {row}")
            u = row[0].strip()
            v = row[1].strip()
            w = float(row[2])
            edges.append((u, v, w))
    return edges
