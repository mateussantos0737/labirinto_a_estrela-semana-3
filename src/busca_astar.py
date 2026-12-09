import heapq
from src.no import No


class BuscaAStar:
    """Implementação da busca A* em grades ortogonais."""

    @staticmethod
    def heuristica(posicao_atual, objetivo):
        linha_atual, coluna_atual = posicao_atual
        linha_objetivo, coluna_objetivo = objetivo
        return abs(linha_atual - linha_objetivo) + abs(coluna_atual - coluna_objetivo)

    @staticmethod
    def reconstruir_caminho(no_final):
        if no_final is None:
            return None

        caminho = []
        atual = no_final
        while atual is not None:
            caminho.append(atual.posicao)
            atual = atual.pai
        caminho.reverse()
        return caminho

    def encontrar_caminho(self, labirinto):
        inicio = tuple(labirinto.inicio)
        objetivo = tuple(labirinto.objetivo)

        if not labirinto.posicao_valida(inicio) or not labirinto.posicao_valida(objetivo):
            return None

        if inicio == objetivo:
            return [inicio]

        h_inicial = self.heuristica(inicio, objetivo)
        no_inicial = No(inicio, pai=None, custo=0)

        fronteira = []
        contador = 0
        # Armazena (f, contador, no) para ordenar por f e desempatar por ordem de inserção
        heapq.heappush(fronteira, (h_inicial, contador, no_inicial))

        melhor_custo_g = {inicio: 0}
        explorados = set()

        while fronteira:
            _, _, atual = heapq.heappop(fronteira)
            pos_atual = atual.posicao

            if pos_atual in explorados:
                continue

            if pos_atual == objetivo:
                return self.reconstruir_caminho(atual)

            explorados.add(pos_atual)

            for vizinho_pos in labirinto.vizinhos(pos_atual):
                if vizinho_pos in explorados:
                    continue

                novo_g = atual.custo + 1
                if novo_g < melhor_custo_g.get(vizinho_pos, float("inf")):
                    melhor_custo_g[vizinho_pos] = novo_g
                    novo_h = self.heuristica(vizinho_pos, objetivo)
                    novo_f = novo_g + novo_h
                    prox_no = No(vizinho_pos, pai=atual, custo=novo_g)
                    contador += 1
                    heapq.heappush(fronteira, (novo_f, contador, prox_no))

        return None