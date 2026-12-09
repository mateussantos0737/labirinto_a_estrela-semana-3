class Visualizador:
    """Exibe o labirinto no terminal."""
    @staticmethod
    def mostrar(labirinto, caminho=None):
        caminho = set(caminho or [])
        for i, linha in enumerate(labirinto.grade):
            simbolos = []
            for j, valor in enumerate(linha):
                pos = (i, j)
                if pos == labirinto.inicio:
                    simbolos.append("S")
                elif pos == labirinto.objetivo:
                    simbolos.append("G")
                elif valor == 1:
                    simbolos.append("#")
                elif pos in caminho:
                    simbolos.append("*")
                else:
                    simbolos.append(".")
            print(" ".join(simbolos))
