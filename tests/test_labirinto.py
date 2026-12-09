import unittest
from src.labirinto import Labirinto

class TestLabirinto(unittest.TestCase):
    def setUp(self):
        self.lab = Labirinto([[0, 0, 1], [1, 0, 0], [0, 0, 0]], (0, 0), (2, 2))

    def test_inicio_objetivo(self):
        self.assertEqual(self.lab.inicio, (0, 0))
        self.assertEqual(self.lab.objetivo, (2, 2))

    def test_posicao_livre(self):
        self.assertTrue(self.lab.posicao_valida((0, 1)))

    def test_parede(self):
        self.assertFalse(self.lab.posicao_valida((0, 2)))

    def test_fora_da_grade(self):
        self.assertFalse(self.lab.posicao_valida((3, 0)))

    def test_vizinhos_excluem_parede(self):
        self.assertEqual(self.lab.vizinhos((0, 0)), [(0, 1)])
