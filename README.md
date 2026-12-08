# GRASP-TSP

Implementação da meta-heurística **GRASP (Greedy Randomized Adaptive Search Procedure)** aplicada ao **Problema do Caixeiro-Viajante (Traveling Salesman Problem — TSP)**, utilizando Python.

## Sobre o projeto

O objetivo deste projeto é implementar e demonstrar o funcionamento do algoritmo GRASP na resolução de um problema clássico de otimização combinatória: encontrar uma rota de menor distância que visite todas as cidades exatamente uma vez e retorne à cidade de origem.

A implementação combina construção gulosa randomizada e busca local para encontrar soluções de boa qualidade.

## Funcionamento do algoritmo

O GRASP é dividido em duas fases principais:

### 1. Construção Gulosa Randomizada

- Seleciona uma cidade inicial aleatoriamente.
- Avalia as cidades ainda não visitadas.
- Calcula os custos de deslocamento.
- Constrói uma Lista Restrita de Candidatos (RCL).
- Seleciona aleatoriamente uma cidade pertencente à RCL.

O parâmetro **α (alpha)** controla o nível de aleatoriedade da construção.

### 2. Busca Local — 2-opt

Após construir uma rota, o algoritmo aplica a busca local utilizando o operador 2-opt.

Essa técnica realiza trocas de arestas e inverte segmentos da rota sempre que encontra uma configuração de menor custo.

### 3. Seleção da melhor solução

O processo é repetido durante um número determinado de iterações. Ao final, o algoritmo retorna a melhor rota encontrada.

## Tecnologias utilizadas

- **Python 3.12:** linguagem de programação.
- **Matplotlib:** geração de gráficos e visualização das rotas.
- **Math:** cálculos matemáticos e distâncias euclidianas.
- **Random:** operações de aleatoriedade.
- **Time:** medição do tempo de execução.

## Estrutura do projeto

```text
GRASPcana/
│
├── grasp_tsp.py
├── README.md
├── LICENSE
└── .gitignore
```

## Requisitos

- Python 3.12 ou superior compatível com as dependências.
- Pip (gerenciador de pacotes do Python).

## Instalação

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta do projeto:

```bash
cd GRASPcana
```

Instale a dependência:

```bash
pip install matplotlib
```

## Execução

Execute o arquivo principal:

```bash
python grasp_tsp.py
```

O programa apresenta no terminal:

- Quantidade de cidades.
- Número de iterações.
- Valor do parâmetro alpha.
- Rota antes da busca local.
- Melhor rota encontrada.
- Distância total percorrida.
- Percentual de melhoria.
- Tempo de execução.

Também são gerados três gráficos:

1. Rota antes da busca local.
2. Melhor rota encontrada pelo GRASP.
3. Curva de convergência do algoritmo.

## Parâmetros de configuração

Os principais parâmetros podem ser modificados diretamente no código:

| Parâmetro | Valor inicial | Descrição |
|---|---:|---|
| ITERACOES | 1000 | Número de iterações do GRASP |
| ALPHA | 0.3 | Nível de aleatoriedade |
| EPSILON | 1e-9 | Tolerância numérica |
| random.seed | 42 | Semente para reprodução dos experimentos |

## Objetivo acadêmico

Este projeto tem finalidade acadêmica e busca demonstrar a aplicação de meta-heurísticas em problemas de otimização combinatória.

Como evolução, pretende-se realizar experimentos com diferentes valores de alpha, comparar o GRASP com estratégias gulosas tradicionais e avaliar a qualidade das soluções e o tempo de execução.

## Referências

FEO, T. A.; RESENDE, M. G. C. Greedy Randomized Adaptive Search Procedures. *Journal of Global Optimization*, v. 6, p. 109–133, 1995.

RESENDE, M. G. C.; RIBEIRO, C. C. *Optimization by GRASP: Greedy Randomized Adaptive Search Procedures*. Springer, 2016.

---

**Projeto desenvolvido para fins acadêmicos e de estudo de algoritmos de otimização.**
