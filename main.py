"""
main.py - Menú interactivo para ejecutar Prim, Kruskal, Dijkstra y Huffman.
Cumple los requisitos: ejecuta algoritmo, genera PNGs, muestra en consola, guarda en docs/resultados.

Docstrings: PEP-257
"""
import os

from algoritmos.dijkstra import draw_dijkstra
from algoritmos.huffman import huffman_from_text
from algoritmos.kruskal import kruskal_mst
from algoritmos.prim import prim_mst
from algoritmos.utils import ensure_dirs, read_graph_csv


def save_to_docs(filename: str, content: str):
    """Guarda un texto en docs/resultados/filename."""
    ensure_dirs()
    path = os.path.join("docs", "resultados", filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Guardado: {path}")

def run_prim():
    csv_path = input("Ruta al CSV del grafo (prim). Presiona Enter para usar 'data/grafo.csv' por defecto: ").strip() or "data/grafo.csv"
    edges = read_graph_csv(csv_path)
    mst = prim_mst(edges)
    text = "MST Prim:\n" + "\n".join([f"{u} - {v} : {w}" for u,v,w in mst])
    print(text)
    save_to_docs("prim_result.txt", text)
    print("Imagen: images/prim_mst.png")

def run_kruskal():
    csv_path = input("Ruta al CSV del grafo (kruskal). Presiona Enter para usar 'data/grafo.csv' por defecto: ").strip() or "data/grafo.csv"
    edges = read_graph_csv(csv_path)
    mst = kruskal_mst(edges)
    text = "MST Kruskal:\n" + "\n".join([f"{u} - {v} : {w}" for u,v,w in mst])
    print(text)
    save_to_docs("kruskal_result.txt", text)
    print("Imagen: images/kruskal_mst.png")

def run_dijkstra():
    csv_path = input("Ruta al CSV del grafo (dijkstra). Presiona Enter para usar 'data/grafo.csv' por defecto: ").strip() or "data/grafo.csv"
    edges = read_graph_csv(csv_path)
    source = input("Nodo origen para Dijkstra: ").strip()
    dist, prev = draw_dijkstra(edges, source)
    # guardar distancias y rutas
    lines = []
    lines.append(f"Origen: {source}\nDistancias:")
    for n in sorted(dist.keys()):
        lines.append(f"{n}: {dist[n]}")
    lines.append("\nRutas:")
    for n in sorted(prev.keys()):
        if dist[n] == float('inf'):
            lines.append(f"{n}: No alcanzable")
        else:
            # reconstruir ruta
            path = []
            cur = n
            while cur is not None:
                path.append(cur)
                cur = prev[cur]
            path = list(reversed(path))
            lines.append(f"{n}: {' -> '.join(path)}")
    content = "\n".join(lines)
    save_to_docs("dijkstra_result.txt", content)
    print("Imagen: images/dijkstra_paths.png")

def run_huffman():
    txt_path = input("Ruta al archivo .txt para Huffman. Presiona Enter para 'data/texto.txt': ").strip() or "data/texto.txt"
    if not os.path.exists(txt_path):
        print("Archivo no encontrado:", txt_path)
        return
    with open(txt_path, "r", encoding="utf-8") as f:
        text = f.read()
    freqs, codes, root = huffman_from_text(text)
    # guardar tabla de códigos
    lines = []
    lines.append("Tabla de códigos:")
    for s,c in sorted(codes.items()):
        display_s = s if s != "\n" else "\\n"
        lines.append(f"{repr(display_s)} : {c}")
    save_to_docs("huffman_codes.txt", "\n".join(lines))
    print("Imagenes: images/huffman_tree.png, images/huffman_freq.png")

def menu():
    ensure_dirs()
    while True:
        print("\n--- Proyecto Final: Algoritmos Avanzados ---")
        print("1. Ejecutar Prim")
        print("2. Ejecutar Kruskal")
        print("3. Ejecutar Dijkstra")
        print("4. Ejecutar Huffman")
        print("5. Salir")
        choice = input("Elija una opción: ").strip()
        if choice == "1":
            run_prim()
        elif choice == "2":
            run_kruskal()
        elif choice == "3":
            try:
                run_dijkstra()
            except Exception as e:
                print("Error en Dijkstra:", e)
        elif choice == "4":
            run_huffman()
        elif choice == "5":
            print("Saliendo...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    menu()
