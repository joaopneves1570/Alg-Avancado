import sys
from heapq import heappop, heappush


def menor_resistencia(grafo, destino):
    melhor = [float("inf")] * len(grafo)
    melhor[1] = 0
    fila = [(0, 1)]  # (resistência necessária, cidade)

    while fila:
        resistencia, cidade = heappop(fila)

        # Já encontramos uma rota melhor desde que este par entrou na fila.
        if resistencia > melhor[cidade]:
            continue

        if cidade == destino:
            return resistencia

        for vizinho, esburacamento in grafo[cidade]:
            candidato = max(resistencia, esburacamento)

            if candidato < melhor[vizinho]:
                melhor[vizinho] = candidato
                heappush(fila, (candidato, vizinho))

    return -1


def main():
    ler = sys.stdin.readline
    n, m = map(int, ler().split())
    grafo = [[] for _ in range(n + 1)]

    for _ in range(m):
        a, b, r = map(int, ler().split())
        grafo[a].append((b, r))
        grafo[b].append((a, r))  # A estrada é de mão dupla.

    print(menor_resistencia(grafo, n))


if __name__ == "__main__":
    main()