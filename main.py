class Grafo:
    
    def __init__(self, vertices, eh_direcionado=False):
        self.qtd_vertices = vertices
        self.direcionado = eh_direcionado
        self.lista_adj = {i: [] for i in range(vertices)}
    
    def inserir_aresta(self, v1, v2):
        if v2 not in self.lista_adj[v1]:
            self.lista_adj[v1].append(v2)
        if not self.direcionado and v1 not in self.lista_adj[v2]:
            self.lista_adj[v2].append(v1)
    
    def vizinhos(self, vertice):
        return self.lista_adj[vertice]
    
    def existe_conexao(self, origem, destino):
        return destino in self.lista_adj[origem]
    
    def mostrar_estrutura(self):
        print("\nLista de Adjacência:")
        for v in range(self.qtd_vertices):
            vizinhos_str = ", ".join(map(str, self.lista_adj[v]))
            simbolo = "→" if self.direcionado else "↔"
            print(f"  Vértice {v} {simbolo} [{vizinhos_str}]")
    
    def buscar_caminho_ham(self, inicio=0):
        visitados = set()
        sequencia = []
        
        if self._explorar(inicio, visitados, sequencia):
            return sequencia
        
        return None
    
    def _explorar(self, atual, visitados, sequencia):
        visitados.add(atual)
        sequencia.append(atual)
        
        if len(sequencia) == self.qtd_vertices:
            return True
        
        for proximo in self.lista_adj[atual]:
            if proximo not in visitados:
                if self._explorar(proximo, visitados, sequencia):
                    return True
        
        visitados.remove(atual)
        sequencia.pop()
        return False
    
    def tentar_todos_inicios(self):
        for v in range(self.qtd_vertices):
            resultado = self.buscar_caminho_ham(v)
            if resultado:
                return resultado
        return None


def criar_grafo_exemplo_a():
    print("\n" + "="*70)
    print("TESTE A: Grafo não direcionado - Configuração em cadeia")
    print("="*70)
    
    g = Grafo(5, eh_direcionado=False)
    
    conexoes = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 4)]
    
    print("\nConexões estabelecidas:")
    for a, b in conexoes:
        g.inserir_aresta(a, b)
        print(f"  [{a}] ↔ [{b}]")
    
    g.mostrar_estrutura()
    
    print("\nBuscando caminho hamiltoniano...")
    caminho = g.tentar_todos_inicios()
    
    if caminho:
        print(f"✓ Solução encontrada: {' ⟶ '.join(map(str, caminho))}")
    else:
        print("✗ Nenhum caminho hamiltoniano existe.")
    
    return g, caminho


def criar_grafo_exemplo_b():
    print("\n" + "="*70)
    print("TESTE B: Grafo direcionado - Estrutura linear")
    print("="*70)
    
    g = Grafo(4, eh_direcionado=True)
    
    conexoes = [(0, 1), (1, 2), (2, 3), (0, 3)]
    
    print("\nConexões estabelecidas:")
    for a, b in conexoes:
        g.inserir_aresta(a, b)
        print(f"  [{a}] → [{b}]")
    
    g.mostrar_estrutura()
    
    print("\nBuscando caminho hamiltoniano...")
    caminho = g.tentar_todos_inicios()
    
    if caminho:
        print(f"✓ Solução encontrada: {' ⟶ '.join(map(str, caminho))}")
    else:
        print("✗ Nenhum caminho hamiltoniano existe.")
    
    return g, caminho


def criar_grafo_exemplo_c():
    print("\n" + "="*70)
    print("TESTE C: Grafo desconectado - Sem solução")
    print("="*70)
    
    g = Grafo(6, eh_direcionado=False)
    
    conexoes = [(0, 1), (1, 2), (3, 4), (4, 5)]
    
    print("\nConexões estabelecidas:")
    for a, b in conexoes:
        g.inserir_aresta(a, b)
        print(f"  [{a}] ↔ [{b}]")
    
    g.mostrar_estrutura()
    
    print("\nBuscando caminho hamiltoniano...")
    caminho = g.tentar_todos_inicios()
    
    if caminho:
        print(f"✓ Solução encontrada: {' ⟶ '.join(map(str, caminho))}")
    else:
        print("✗ Nenhum caminho hamiltoniano existe.")
    
    return g, caminho


def criar_grafo_exemplo_d():
    print("\n" + "="*70)
    print("TESTE D: Grafo totalmente conectado")
    print("="*70)
    
    g = Grafo(5, eh_direcionado=False)
    
    print("\nConexões estabelecidas:")
    contador = 0
    for i in range(5):
        for j in range(i + 1, 5):
            g.inserir_aresta(i, j)
            contador += 1
            if contador <= 5:
                print(f"  [{i}] ↔ [{j}]")
    
    if contador > 5:
        print(f"  ... (total de {contador} conexões)")
    
    g.mostrar_estrutura()
    
    print("\nBuscando caminho hamiltoniano...")
    caminho = g.tentar_todos_inicios()
    
    if caminho:
        print(f"✓ Solução encontrada: {' ⟶ '.join(map(str, caminho))}")
    else:
        print("✗ Nenhum caminho hamiltoniano existe.")
    
    return g, caminho


def executar():
    print("\n" + "╔"+"═"*68+"╗")
    print("║" + " "*15 + "BUSCA DE CAMINHO HAMILTONIANO" + " "*24 + "║")
    print("║" + " "*20 + "Implementação com Backtracking" + " "*18 + "║")
    print("╚"+"═"*68+"╝")
    
    testes = [criar_grafo_exemplo_a, criar_grafo_exemplo_b, 
              criar_grafo_exemplo_c, criar_grafo_exemplo_d]
    
    registros = []
    
    for funcao_teste in testes:
        grafo, solucao = funcao_teste()
        registros.append((grafo, solucao))
        print()
    
    print("\n" + "="*70)
    print("RELATÓRIO FINAL")
    print("="*70)
    
    for idx, (grafo, solucao) in enumerate(registros, 1):
        if solucao:
            print(f"Teste {idx}: ✓ SUCESSO - Caminho: {' ⟶ '.join(map(str, solucao))}")
        else:
            print(f"Teste {idx}: ✗ FALHA - Caminho não encontrado")
    
    print("\n" + "="*70)
    print("Programa finalizado com êxito!")
    print("="*70 + "\n")


if __name__ == "__main__":
    executar()
