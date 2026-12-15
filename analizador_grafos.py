"""
Laboratorio-OSINT
Analizador educativo de grafos.
Version: 0.1.0
Licencia: MIT
"""

import csv
import networkx as nx
import matplotlib.pyplot as plt


def crear_grafo():
    grafo = nx.Graph()

    # Relaciones completamente ficticias
    relaciones = [
        ("A", "B"),
        ("A", "C"),
        ("A", "D"),
        ("B", "D"),
        ("C", "E"),
        ("D", "E"),
        ("E", "F"),
        ("A", "F"),
    ]

    grafo.add_edges_from(relaciones)
    return grafo


def analizar_grafo(grafo):
    centralidad = nx.degree_centrality(grafo)
    intermediacion = nx.betweenness_centrality(grafo)

    print("\n=== LABORATORIO OSINT ===")
    print("Version 0.1.0")
    print(f"Nodos: {grafo.number_of_nodes()}")
    print(f"Conexiones: {grafo.number_of_edges()}")
    print(f"Densidad: {nx.density(grafo):.3f}")

    resultados = []

    for nodo in sorted(grafo.nodes()):
        resultado = {
            "nodo": nodo,
            "conexiones": grafo.degree(nodo),
            "centralidad": round(centralidad[nodo], 4),
            "intermediacion": round(intermediacion[nodo], 4),
        }

        resultados.append(resultado)
        print(resultado)

    return resultados


def exportar_resultados(resultados):
    with open(
        "resultados.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as archivo:
        escritor = csv.DictWriter(
            archivo,
            fieldnames=[
                "nodo",
                "conexiones",
                "centralidad",
                "intermediacion",
            ]
        )

        escritor.writeheader()
        escritor.writerows(resultados)

    print("\nResultados guardados en resultados.csv")


def visualizar_grafo(grafo):
    posiciones = nx.spring_layout(grafo, seed=42)

    plt.figure(figsize=(10, 7))

    nx.draw_networkx(
        grafo,
        posiciones,
        node_color="#2563EB",
        node_size=[
            700 + grafo.degree(n) * 300
            for n in grafo.nodes()
        ],
        font_color="white",
        font_weight="bold",
        edge_color="#94A3B8",
        width=2,
    )

    plt.title("Laboratorio-OSINT | Analisis de redes")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig("grafo.png", dpi=300)
    plt.show()


def main():
    grafo = crear_grafo()
    resultados = analizar_grafo(grafo)
    exportar_resultados(resultados)
    visualizar_grafo(grafo)


if __name__ == "__main__":
    main()
