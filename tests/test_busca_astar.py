import unittest
from src.busca_astar import BuscaAStar
from src.labirinto import Labirinto


class TestBuscaAStar(unittest.TestCase):
    def setUp(self):
        self.busca = BuscaAStar()

    def test_heuristica_manhattan(self):
        self.assertEqual(self.busca.heuristica((0, 1), (2, 3)), 4)

    def test_encontra_caminho_valido_sem_atravessar_paredes(self):
        grade = [
            [0, 0, 0],
            [1, 1, 0],
            [0, 0, 0],
        ]
        lab = Labirinto(grade, (0, 0), (2, 2))
        caminho = self.busca.encontrar_caminho(lab)

        self.assertIsNotNone(caminho)
        self.assertEqual(caminho[0], lab.inicio)
        self.assertEqual(caminho[-1], lab.objetivo)

        for anterior, atual in zip(caminho, caminho[1:]):
            self.assertTrue(lab.posicao_valida(atual))
            distancia_passo = abs(atual[0] - anterior[0]) + abs(atual[1] - anterior[1])
            self.assertEqual(distancia_passo, 1)

    def test_inicio_igual_objetivo(self):
        lab = Labirinto([[0, 0], [0, 0]], (1, 1), (1, 1))
        self.assertEqual(self.busca.encontrar_caminho(lab), [(1, 1)])

    def test_sem_rota_retorna_none(self):
        lab = Labirinto([[0, 1, 0], [1, 1, 1], [0, 1, 0]], (0, 0), (2, 2))
        self.assertIsNone(self.busca.encontrar_caminho(lab))

    def test_objetivo_em_parede_retorna_none(self):
        lab = Labirinto([[0, 0], [0, 1]], (0, 0), (1, 1))
        self.assertIsNone(self.busca.encontrar_caminho(lab))