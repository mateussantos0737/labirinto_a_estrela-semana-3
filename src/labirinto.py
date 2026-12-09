class Labirinto:
    """Grade: 0 representa espaço livre; 1 representa parede."""

    def __init__(self, grade, inicio, objetivo):
        if not grade or not grade[0]:
            raise ValueError("A grade não pode ser vazia.")
        largura = len(grade[0])
        if any(len(linha) != largura for linha in grade):
            raise ValueError("Todas as linhas devem ter o mesmo tamanho.")
        self.grade = [linha[:] for linha in grade]
        self.inicio = tuple(inicio)
        self.objetivo = tuple(objetivo)

    def posicao_valida(self, posicao):
        linha, coluna = posicao
        return (0 <= linha < len(self.grade)
                and 0 <= coluna < len(self.grade[0])
                and self.grade[linha][coluna] == 0)

    def vizinhos(self, posicao):
        linha, coluna = posicao
        candidatos = [(linha-1, coluna), (linha+1, coluna),
                      (linha, coluna-1), (linha, coluna+1)]
        return [p for p in candidatos if self.posicao_valida(p)]
