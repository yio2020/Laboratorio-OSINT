import unittest
import networkx as nx
from analizador_grafos import crear_grafo


class TestAnalizador(unittest.TestCase):

    def setUp(self):
        self.grafo = crear_grafo()

    def test_nodos(self):
        self.assertEqual(self.grafo.number_of_nodes(), 6)

    def test_conexiones(self):
        self.assertEqual(self.grafo.number_of_edges(), 8)

    def test_densidad(self):
        self.assertAlmostEqual(nx.density(self.grafo), 8 / 15)

    def test_centralidad(self):
        centralidad = nx.degree_centrality(self.grafo)
        self.assertAlmostEqual(centralidad["A"], 0.8)

    def test_red_conectada(self):
        self.assertTrue(nx.is_connected(self.grafo))

    def test_intermediacion(self):
        valores = nx.betweenness_centrality(self.grafo)
        self.assertAlmostEqual(valores["A"], 0.35)


if __name__ == "__main__":
    unittest.main()
