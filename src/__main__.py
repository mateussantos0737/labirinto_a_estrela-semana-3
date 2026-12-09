from src.busca_astar import BuscaAStar
from src.labirinto import Labirinto
from src.visualizador import Visualizador


def main():
    grade = [
        [0, 0, 0, 1, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0],
    ]
    labirinto = Labirinto(grade, (0, 0), (4, 4))
    busca = BuscaAStar()
    caminho = busca.encontrar_caminho(labirinto)

    print("S = início | G = objetivo | # = parede | * = caminho")
    Visualizador.mostrar(labirinto, caminho=caminho)

    if caminho is not None:
        print(f"Caminho encontrado ({len(caminho) - 1} passos): {caminho}")
    else:
        print("Não foi possível encontrar um caminho até o objetivo.")


if __name__ == "__main__":
    main()
