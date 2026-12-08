
import math
import random
import time
import matplotlib.pyplot as plt

# Parametros do algoritmo
ITERACOES = 1000
ALPHA = 0.3
EPSILON = 1e-9

# Coordenadas das cidades
cidades = {
    "A": (0, 0),
    "B": (2, 6),
    "C": (5, 3),
    "D": (6, 8),
    "E": (8, 2),
    "F": (9, 7),
    "G": (3, 9),
    "H": (1, 3)
}


# Calcula a distancia euclidiana
def distancia(cidade1, cidade2):
    x1, y1 = cidades[cidade1]
    x2, y2 = cidades[cidade2]

    return math.hypot(x2 - x1, y2 - y1)


# Constroi a matriz de distancias
def calcular_matriz_distancias():
    return {
        (a, b): distancia(a, b)
        for a in cidades
        for b in cidades
    }


distancias = calcular_matriz_distancias()


# Calcula o custo total de uma rota
def calcular_custo(rota):
    custo = 0

    for i in range(len(rota)):
        atual = rota[i]
        proxima = rota[(i + 1) % len(rota)]

        custo += distancias[atual, proxima]

    return custo


# Fase 1: construcao gulosa randomizada
def construir_solucao(alpha):
    nao_visitadas = list(cidades.keys())

    inicial = random.choice(nao_visitadas)

    rota = [inicial]
    nao_visitadas.remove(inicial)

    while nao_visitadas:
        atual = rota[-1]

        # Calcula os custos dos candidatos
        custos = {
            cidade: distancias[atual, cidade]
            for cidade in nao_visitadas
        }

        menor = min(custos.values())
        maior = max(custos.values())

        # Calcula o limite da RCL
        limite = menor + alpha * (maior - menor)

        # Lista Restrita de Candidatos
        rcl = [
            cidade
            for cidade in nao_visitadas
            if custos[cidade] <= limite + EPSILON
        ]

        # Escolha aleatoria dentro da RCL
        escolhida = random.choice(rcl)

        rota.append(escolhida)
        nao_visitadas.remove(escolhida)

    return rota


# Fase 2: busca local utilizando 2-opt
def busca_local(rota):
    rota = rota.copy()
    n = len(rota)

    melhorou = True

    while melhorou:
        melhorou = False

        for i in range(n - 1):
            for j in range(i + 2, n):

                # Evita arestas adjacentes
                if i == 0 and j == n - 1:
                    continue

                a = rota[i]
                b = rota[i + 1]
                c = rota[j]
                d = rota[(j + 1) % n]

                custo_atual = (
                    distancias[a, b] +
                    distancias[c, d]
                )

                novo_custo = (
                    distancias[a, c] +
                    distancias[b, d]
                )

                # Verifica se existe melhoria
                if novo_custo < custo_atual - EPSILON:

                    # Inverte o segmento da rota
                    rota[i + 1:j + 1] = reversed(
                        rota[i + 1:j + 1]
                    )

                    melhorou = True
                    break

            if melhorou:
                break

    return rota


# Algoritmo GRASP
def grasp(iteracoes, alpha):
    melhor_rota = None
    melhor_rota_inicial = None
    melhor_custo = float("inf")

    historico = []

    for i in range(iteracoes):

        # Fase 1: construcao
        rota_inicial = construir_solucao(alpha)

        # Fase 2: busca local
        rota = busca_local(rota_inicial)

        custo = calcular_custo(rota)

        # Atualiza a melhor solucao
        if custo < melhor_custo:
            melhor_rota = rota.copy()
            melhor_rota_inicial = rota_inicial.copy()
            melhor_custo = custo

        historico.append(melhor_custo)

    return (
        melhor_rota,
        melhor_custo,
        historico,
        melhor_rota_inicial
    )


# Exibe graficamente uma rota
def plotar_rota(rota, titulo):
    rota_fechada = rota + [rota[0]]

    x = [cidades[c][0] for c in rota_fechada]
    y = [cidades[c][1] for c in rota_fechada]

    plt.figure(figsize=(8, 6))

    plt.plot(
        x, y,
        marker="o",
        linewidth=2
    )

    for cidade, (cx, cy) in cidades.items():
        plt.annotate(
            cidade,
            (cx, cy),
            xytext=(8, 8),
            textcoords="offset points"
        )

    plt.title(titulo)
    plt.xlabel("Coordenada X")
    plt.ylabel("Coordenada Y")
    plt.axis("equal")
    plt.grid(True)
    plt.tight_layout()


# Exibe o grafico de convergencia
def plotar_convergencia(historico):
    plt.figure(figsize=(10, 5))

    plt.plot(
        range(1, len(historico) + 1),
        historico,
        linewidth=2
    )

    plt.title("Convergencia do GRASP")
    plt.xlabel("Iteracoes")
    plt.ylabel("Melhor custo encontrado")
    plt.grid(True)
    plt.tight_layout()


# Programa principal
def main():
    random.seed(42)

    inicio = time.perf_counter()

    (
        melhor_rota,
        melhor_custo,
        historico,
        rota_inicial
    ) = grasp(ITERACOES, ALPHA)

    fim = time.perf_counter()

    tempo = fim - inicio

    custo_inicial = calcular_custo(rota_inicial)

    melhoria = (
        (custo_inicial - melhor_custo)
        / custo_inicial
    ) * 100

    print("=" * 45)
    print("GRASP - PROBLEMA DO CAIXEIRO VIAJANTE")
    print("=" * 45)

    print(f"Quantidade de cidades: {len(cidades)}")
    print(f"Iteracoes: {ITERACOES}")
    print(f"Alpha: {ALPHA}")

    print("\nRota antes da busca local:")
    print(" -> ".join(rota_inicial + [rota_inicial[0]]))

    print(f"Custo inicial: {custo_inicial:.4f}")

    print("\nMelhor rota encontrada:")
    print(" -> ".join(melhor_rota + [melhor_rota[0]]))

    print(f"Distancia total: {melhor_custo:.4f}")
    print(f"Melhoria: {melhoria:.2f}%")
    print(f"Tempo de execucao: {tempo:.6f} segundos")

    plotar_rota(
        rota_inicial,
        "Rota antes da busca local"
    )

    plotar_rota(
        melhor_rota,
        "Melhor rota encontrada pelo GRASP"
    )

    plotar_convergencia(historico)

    plt.show()


if __name__ == "__main__":
    main()
