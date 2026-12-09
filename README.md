# Projeto A* — Semana 3

## Protótipo 2: O cérebro do sistema
### Estrutura
- `src/labirinto.py`: grade, validação e vizinhos.
- `src/no.py`: posição, predecessor e custo.
- `src/busca_astar.py`: pontos de implementação da busca A*.
- `src/visualizador.py`: exibição no terminal.
- `tests/`: testes das classes e comportamento esperado da busca.

### Nós implementamos nesta semana
1. Heurística de distância de Manhattan.
2. Seleção do nó com menor `f(n) = g(n) + h(n)`.
3. Atualização de custos e predecessores.
4. Reconstrução do caminho.
5. Retorno de `None` quando não houver rota.
