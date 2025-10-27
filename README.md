# Busca de Caminho Hamiltoniano usando Backtracking

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Status](https://img.shields.io/badge/Status-Completo-success)

## 📑 Sumário

- [Sobre o Projeto](#-sobre-o-projeto)
- [Fundamentação Teórica](#-fundamentação-teórica)
- [Implementação](#-implementação)
- [Instruções de Uso](#-instruções-de-uso)
- [Estrutura de Arquivos](#-estrutura-de-arquivos)
- [Análise Técnica](#-análise-técnica)
  - [Classificação em Classes de Complexidade](#1-classificação-em-classes-de-complexidade)
  - [Complexidade Temporal](#2-complexidade-temporal)
  - [Teorema Mestre](#3-teorema-mestre)
  - [Análise por Casos](#4-análise-por-casos)
- [Casos de Teste](#-casos-de-teste)
- [Créditos](#-créditos)

---

## 🎯 Sobre o Projeto

Este projeto implementa uma solução computacional para identificar **Caminhos Hamiltonianos** em grafos, sejam eles direcionados ou não direcionados. Um Caminho Hamiltoniano é definido como uma sequência de vértices onde cada vértice do grafo é visitado exatamente uma vez.

### Definições Importantes

**Caminho**: Sequência ordenada de vértices conectados por arestas.

**Hamiltoniano**: Propriedade de visitar todos os vértices exatamente uma vez.

**Diferença do Ciclo**: Não necessita retornar ao vértice inicial.

### Exemplo Ilustrativo

```
Considere o grafo: A--B--C--D
                   |     |
                   +-----+

Caminho Hamiltoniano válido: A → B → C → D
```

---

## 🧠 Fundamentação Teórica

O problema de encontrar Caminhos Hamiltonianos é um problema clássico em Ciência da Computação, intimamente relacionado ao **Problema do Caixeiro Viajante (TSP)**. Este projeto utiliza **Backtracking**, uma técnica algorítmica que explora sistematicamente todas as possibilidades até encontrar uma solução válida.

### Backtracking

O backtracking funciona através de:
1. **Escolha**: Seleciona um vértice candidato
2. **Exploração**: Tenta construir o caminho a partir dessa escolha
3. **Verificação**: Se não levar a solução, desfaz a escolha (backtrack)
4. **Repetição**: Tenta próxima alternativa

---

## 💻 Implementação

### Arquitetura da Solução

A implementação foi estruturada em torno de uma classe `Grafo` que encapsula:

- **Estrutura de dados**: Lista de adjacência para representar conexões
- **Métodos de manipulação**: Inserção de arestas e consultas
- **Algoritmo de busca**: Implementação recursiva do backtracking

### Componentes Principais

#### Classe Grafo

```python
class Grafo:
    def __init__(self, vertices, eh_direcionado=False)
    def inserir_aresta(self, v1, v2)
    def buscar_caminho_ham(self, inicio=0)
    def tentar_todos_inicios()
```

**Diferencial**: Usa lista de adjacência ao invés de matriz, otimizando espaço para grafos esparsos.

#### Algoritmo de Busca

O método `_explorar()` implementa o backtracking recursivo:

1. **Marca** o vértice atual como visitado
2. **Adiciona** à sequência do caminho
3. **Verifica** se todos os vértices foram visitados (caso base)
4. **Explora** recursivamente os vizinhos não visitados
5. **Desfaz** as marcações se não encontrar solução (backtrack)

### Fluxo de Execução

```
início → seleciona vértice → explora vizinhos → encontrou todos? 
   ↑                                                    |
   |                                              sim ↓     ↓ não
   +------------ backtrack <---------------------- sucesso  |
                                                            |
                                                    tenta próximo
```

---

## 🚀 Instruções de Uso

### Requisitos

- Python 3.8 ou superior

### Execução

```bash
python3 main.py
```

O programa executará automaticamente 4 casos de teste demonstrativos.

### Saída Esperada

Para cada teste, o programa exibirá:
- Tipo e configuração do grafo
- Lista de conexões
- Estrutura de adjacência
- Resultado da busca (caminho encontrado ou não)

---

## 📂 Estrutura de Arquivos

```
Projeto-2/
│
├── main.py          # Código fonte principal
└── README.md        # Este documento
```

---

## 📊 Análise Técnica

### 1. Classificação em Classes de Complexidade

#### Teoria da Complexidade Computacional

A teoria da complexidade classifica problemas com base no tempo necessário para resolvê-los:

**Classe P (Tempo Polinomial)**
- Problemas resolvíveis eficientemente
- Tempo: O(n^k) para alguma constante k
- Exemplos: ordenação, busca em árvores

**Classe NP (Tempo Não-determinístico Polinomial)**
- Soluções verificáveis em tempo polinomial
- Não necessariamente resolvíveis eficientemente
- Contém todos os problemas da classe P

**Classe NP-Completo**
- Os problemas "mais difíceis" de NP
- Se um for resolvido em tempo polinomial, todos os NP serão
- Exemplos: SAT, Coloração de Grafos, Clique

**Classe NP-Difícil (NP-Hard)**
- Pelo menos tão difíceis quanto NP-Completo
- Podem não pertencer a NP
- Problemas de otimização geralmente são NP-Difíceis

#### Classificação: Caminho Hamiltoniano é NP-Completo

**Justificativa:**

1. **Pertence a NP**
   - Dada uma sequência de vértices, verificar se é um Caminho Hamiltoniano leva tempo O(n)
   - Basta verificar: todos os n vértices estão presentes, não há repetições, arestas existem entre consecutivos

2. **É NP-Difícil**
   - Prova formal por Richard Karp (1972)
   - Redução polinomial a partir do problema SAT
   - Logo, resolver Caminho Hamiltoniano em tempo polinomial implicaria P=NP

3. **Conexão com TSP**
   - Ciclo Hamiltoniano (retorna ao início) é NP-Completo
   - TSP é versão de otimização do Ciclo Hamiltoniano
   - Caminho Hamiltoniano reduz a Ciclo adicionando vértice dummy
   - Todos relacionados e igualmente complexos

4. **Consequências Práticas**
   - Não existe (até hoje) algoritmo eficiente para todos os casos
   - Soluções exatas exploram espaço exponencial
   - Para instâncias grandes, usamos heurísticas e aproximações

**Representação Hierárquica:**

```
                NP-Difícil
        ┌──────────────────────────┐
        │      Classe NP           │
        │  ┌────────────────────┐  │
        │  │   NP-Completo      │  │
        │  │ • Ham. Path        │  │
        │  │ • Ham. Cycle       │  │
        │  │ • TSP (decisão)    │  │
        │  └────────────────────┘  │
        │      ┌──────────┐        │
        │      │ Classe P │        │
        │      └──────────┘        │
        └──────────────────────────┘
```

---

### 2. Complexidade Temporal

#### Análise: O(n! · n)

Onde `n` representa o número de vértices.

#### Derivação da Complexidade

**Estrutura Recursiva:**

```python
def _explorar(atual, visitados, sequencia):
    if len(sequencia) == n:  # O(1)
        return True
    
    for proximo in vizinhos:  # até n iterações
        if proximo not in visitados:  # O(n) - verificação em set
            if _explorar(...):  # recursão
                return True
```

**Árvore de Decisão:**

- **Profundidade**: n (número de posições no caminho)
- **Ramificação no nível i**: aproximadamente (n-i) opções
- **Nós totais**: n × (n-1) × (n-2) × ... × 1 = n!

**Operações por Nó:**

- Verificação `not in visitados`: O(n) usando set em Python
- (Nota: O(1) amortizado, mas O(n) no pior caso)

**Cálculo Total:**

```
T(n) = n! × n
```

**Tabela de Crescimento:**

| n  | Operações Aproximadas | Tempo Estimado* |
|----|-----------------------|-----------------|
| 5  | 600                  | < 1ms          |
| 10 | 3,6 × 10⁷            | ~0,4s          |
| 15 | 1,96 × 10¹³          | ~6 horas       |
| 20 | 4,86 × 10¹⁹          | ~15.000 anos   |

*Em CPU moderna (~10⁹ operações/s)

#### Método de Análise: Contagem de Operações

Utilizamos **análise da árvore de recursão**:

1. Identificamos a estrutura recursiva
2. Contamos ramificações em cada nível
3. Calculamos profundidade máxima
4. Multiplicamos por custo de cada operação
5. Somamos todos os níveis da árvore

---

### 3. Teorema Mestre

#### Definição

O Teorema Mestre analisa recorrências na forma:

```
T(n) = a·T(n/b) + f(n)
```

Onde:
- `a` = número de subproblemas
- `b` = fator de redução do tamanho
- `f(n)` = custo combinação/divisão

#### Aplicabilidade ao Problema

**Resposta: NÃO É APLICÁVEL**

**Razões:**

1. **Estrutura Incompatível**
   - Backtracking não divide o problema em subproblemas de tamanho n/b
   - Cada recursão passa de (n, k) para (n, k+1), mantendo n constante
   - Não há "divisão" do problema original

2. **Número Variável de Chamadas**
   - A cada nível, o número de ramificações muda
   - Não temos um `a` constante
   - Depende de quais vértices já foram visitados

3. **Paradigma Diferente**
   
   **Divisão e Conquista** (onde Teorema Mestre se aplica):
   ```python
   def merge_sort(arr):
       if len(arr) <= 1: return arr
       meio = len(arr) // 2
       esq = merge_sort(arr[:meio])     # T(n/2)
       dir = merge_sort(arr[meio:])      # T(n/2)
       return merge(esq, dir)            # O(n)
   # T(n) = 2T(n/2) + O(n) ✓ Teorema Mestre aplicável
   ```
   
   **Backtracking** (nosso caso):
   ```python
   def explorar(pos):
       if pos == n: return True
       for vertice in range(n):  # número variável de opções
           if explorar(pos+1):   # não é T(n/2)!
               return True
   # Não se encaixa na forma do Teorema Mestre ✗
   ```

#### Métodos Adequados

Para análise de backtracking, usamos:
- ✓ Análise da árvore de recursão
- ✓ Contagem direta de operações
- ✓ Indução matemática
- ✗ Teorema Mestre

---

### 4. Análise por Casos

#### Melhor Caso: Θ(n)

**Ocorrência:**
- Primeira tentativa já é solução válida
- Grafo é caminho linear: 0→1→2→...→(n-1)

**Exemplo:**
```
Grafo: 0→1→2→3
Primeira tentativa: [0,1,2,3] ✓
```

**Complexidade:**
- n decisões corretas sucessivas
- Cada verificação: O(1) amortizado
- Total: O(n)

#### Caso Médio: O(n! · n)

**Ocorrência:**
- Grafos típicos aleatórios
- Algumas tentativas de backtracking necessárias

**Características:**
- Explora fração da árvore completa
- Depende da densidade:
  - Grafos densos: encontra caminho mais rápido
  - Grafos esparsos: mais backtracking

**Complexidade Esperada:**
- Ainda exponencial na prática
- Pode haver podas eficientes
- Mas no pior caso chega a O(n! · n)

#### Pior Caso: O(n! · n)

**Ocorrência:**
- Não existe Caminho Hamiltoniano
- Grafo completo (precisa testar muitas permutações)

**Exemplo:**
```
Grafo desconectado:
0--1    2--3--4

Algoritmo testa TODAS as combinações antes de concluir
```

**Complexidade:**
- Explora árvore completa de decisão
- Testa todas as n! permutações possíveis
- Cada nó: O(n) operações
- Total: O(n! · n)

#### Comparação Visual

```
                Tempo de Execução
                      ↑
                      │                    ╱ (Pior Caso)
                      │                 ╱
                      │              ╱
                      │           ╱
                      │        ╱  (Caso Médio)
                      │     ╱
                      │  ╱
                      │╱______ (Melhor Caso)
                      └─────────────────────────→ n
```

#### Estratégias de Melhoria

1. **Heurísticas de Poda**
   - Detectar impossibilidades cedo
   - Verificar conectividade previamente
   - Priorizar vértices com menos vizinhos

2. **Ordenação Inteligente**
   - Explorar primeiro caminhos mais promissores
   - Usar grau dos vértices como heurística

3. **Algoritmos Alternativos**
   - Programação Dinâmica: O(n² × 2ⁿ)
   - Melhor que O(n!) para n > 12
   - Trade-off: usa memória exponencial

4. **Abordagens Aproximadas**
   - Para grafos grandes
   - Algoritmos genéticos
   - Simulated annealing
   - Encontram boas soluções rapidamente

#### Conclusão

O algoritmo é **adequado para grafos pequenos/médios** (n ≤ 15), mas torna-se **impraticável para instâncias grandes** devido ao crescimento fatorial. Em aplicações reais com grafos grandes, utilizam-se heurísticas ou aceitam-se soluções aproximadas.

---

## 🧪 Casos de Teste

O programa inclui 4 casos de teste:

1. **Teste A**: Grafo não direcionado em configuração de cadeia
   - Resultado esperado: ✓ Caminho encontrado

2. **Teste B**: Grafo direcionado linear
   - Resultado esperado: ✓ Caminho encontrado

3. **Teste C**: Grafo desconectado
   - Resultado esperado: ✗ Sem caminho

4. **Teste D**: Grafo totalmente conectado
   - Resultado esperado: ✓ Caminho encontrado

---

## 👨‍💻 Créditos

**Desenvolvedor**: Helio Ernesto
**Disciplina**: Fundamentos de Projeto e Análise de Algoritmos (FPAA)  
**Instituição**: PUC

---
