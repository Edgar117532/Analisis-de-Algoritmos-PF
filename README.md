# Universidad Da Vinci de Guatemala  
# Facultad de Ingeniería, Industria y Tecnología  
# Análisis de Algoritmos  
# Proyecto Final – Implementación y Visualización de Algoritmos Avanzados  
# Estudiante: *Edgar Andrés Samayoa Natareno*  
# Carnet: 20230090  
# Fecha: 02/12/2025

---

# *Proyecto Final: Algoritmos Avanzados con Python*

Este proyecto implementa, analiza y visualiza los algoritmos **Prim**, **Kruskal**, **Dijkstra** y **Huffman**, utilizando **archivos externos de entrada**, generación de *imágenes PNG*, y un flujo de trabajo completo basado en **Gitflow**.

---

# *Objetivo General*
Desarrollar un proyecto integral que implemente, analice y visualice algoritmos avanzados mediante el uso de archivos externos, generación de imágenes PNG y una estructura profesional basada en Gitflow.

---

# *Objetivos Específicos*
- Implementar modularmente los algoritmos:
  - Prim (Árbol de Expansión Mínima)
  - Kruskal (Árbol de Expansión Mínima)
  - Dijkstra (caminos mínimos)
  - Codificación Huffman
- Leer grafos desde archivos `.csv` y textos desde archivos `.txt`.
- Generar imágenes PNG como salida visual obligatoria.
- Documentar el proyecto mediante un **README.md profesional**.
- Aplicar un flujo de trabajo **Gitflow** completo: ramas, merges, PRs, release y tags.
- Explicar la complejidad teórica de cada algoritmo.

---

#   *Fundamentos Teóricos*

---

#   *1. Algoritmo de Prim*
El algoritmo de **Prim** construye un **Árbol de Expansión Mínima (MST)** creciendo desde un nodo inicial y añadiendo siempre la arista más barata que conecte un nodo nuevo al árbol ya construido.

Se utiliza un **montículo (heap)** para seleccionar la arista mínima disponible.

#  Aplicaciones:
- Diseño de redes de cableado
- Conexión de redes de transporte o comunicación
- Infraestructura óptima

# Complejidad:
Usando una cola de prioridad:
