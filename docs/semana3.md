# Semana 3 — Protótipo 2: O cérebro

## Fórmula do A*
`f(n) = g(n) + h(n)`

- `g(n)`: custo real do início até a posição atual.
- `h(n)`: estimativa do custo restante até o objetivo.
- `f(n)`: custo estimado total.

Para movimentos ortogonais, a heurística planejada é a distância de Manhattan.

## Como funciona a validação do caminho
- Começa no início e termina no objetivo.
- Não atravessa paredes.
- Cada passo é para cima, baixo, esquerda ou direita.
