class No:
    """Representa uma posição considerada durante a busca."""
    def __init__(self, posicao, pai=None, custo=0):
        self.posicao = tuple(posicao)
        self.pai = pai
        self.custo = custo

    def __repr__(self):
        return f"No(posicao={self.posicao}, custo={self.custo})"
