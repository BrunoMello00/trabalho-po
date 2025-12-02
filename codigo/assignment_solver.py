import pulp
import numpy as np
import time
import pandas as pd
from typing import List, Tuple, Dict, Optional
import json

class ProblemaAtribuicao:
    """
    Classe para resolver o Problema de Atribuição usando PuLP.
    """

    def __init__(self, matriz_custos: np.ndarray, nome_problema: str = "Assignment"):
        self.matriz_custos = np.array(matriz_custos, dtype=float)
        self.n = len(matriz_custos)
        self.nome_problema = nome_problema
        self.modelo = None
        self.variaveis = None
        self.solucao = None
        self.tempo_resolucao = None
        self.valor_otimo = None
        self.status = None
        
    def criar_modelo(self) -> None:
        self.modelo = pulp.LpProblem(self.nome_problema, pulp.LpMinimize)

        tuplas = [(i, j) for i in range(self.n) for j in range(self.n)]
        self.variaveis = pulp.LpVariable.dicts("x", tuplas, cat='Binary')

        self.modelo += pulp.lpSum([
            self.matriz_custos[i][j] * self.variaveis[(i, j)]
            for i in range(self.n) for j in range(self.n)
        ]), "Total_Cost"

        for i in range(self.n):
            self.modelo += pulp.lpSum([
                self.variaveis[(i, j)] for j in range(self.n)
            ]) == 1, f"Task_{i}_assignment"

        for j in range(self.n):
            self.modelo += pulp.lpSum([
                self.variaveis[(i, j)] for i in range(self.n)
            ]) == 1, f"Resource_{j}_assignment"
    
    def resolver(self, solver_name: str = "PULP_CBC_CMD", time_limit: Optional[int] = None) -> Dict:
        if self.modelo is None:
            self.criar_modelo()

        inicio = time.time()

        if solver_name == "PULP_CBC_CMD":
            solver = pulp.PULP_CBC_CMD(msg=0)
        else:
            solver = None

        self.modelo.solve(solver)

        fim = time.time()
        self.tempo_resolucao = fim - inicio

        self.status = pulp.LpStatus[self.modelo.status]
        self.valor_otimo = pulp.value(self.modelo.objective) if self.modelo.status == 1 else None

        atribuicoes = []
        if self.modelo.status == 1:
            for i in range(self.n):
                for j in range(self.n):
                    if pulp.value(self.variaveis[(i, j)]) == 1:
                        atribuicoes.append({
                            'task': i,
                            'resource': j,
                            'cost': float(self.matriz_custos[i][j])
                        })

        resultados = {
            'problem_name': self.nome_problema,
            'problem_size': self.n,
            'status': self.status,
            'optimal_value': self.valor_otimo,
            'execution_time': self.tempo_resolucao,
            'assignments': atribuicoes,
            'num_assignments': len(atribuicoes)
        }

        self.solucao = resultados
        return resultados
    
    def obter_matriz_atribuicao(self) -> Optional[np.ndarray]:
        if self.solucao is None:
            return None

        matriz_atribuicao = np.zeros((self.n, self.n))
        for a in self.solucao['assignments']:
            matriz_atribuicao[a['task']][a['resource']] = 1

        return matriz_atribuicao
    
    def imprimir_solucao(self, detailed: bool = True) -> None:
        if self.solucao is None:
            print("Nenhuma solução disponível. Execute resolver() primeiro.")
            return

        print(f"\n{'='*70}")
        print(f"RESULTADO - Problema de Atribuição {self.n}x{self.n}")
        print(f"{'='*70}")
        print(f"Nome do Problema:    {self.solucao['problem_name']}")
        print(f"Status da Solução:   {self.solucao['status']}")
        print(f"Valor Objetivo:      {self.solucao['optimal_value']:.2f}" if self.solucao['optimal_value'] else "N/A")
        print(f"Tempo de Execução:   {self.solucao['execution_time']:.4f} segundos")

        if detailed and self.solucao['assignments']:
            print(f"\n{'Atribuições Encontradas:':^70}")
            print(f"{'-'*70}")
            for a in self.solucao['assignments']:
                print(f"  Tarefa {a['task']:3d} → Recurso {a['resource']:3d}  (Custo: {a['cost']:7.2f})")

        print(f"{'='*70}\n")
    
    def exportar_resultados(self, filepath: str) -> None:
        if self.solucao is None:
            print("Nenhuma solução para exportar. Execute resolver() primeiro.")
            return

        exportable_solution = {
            'problem_name': self.solucao['problem_name'],
            'problem_size': int(self.solucao['problem_size']),
            'status': self.solucao['status'],
            'optimal_value': float(self.solucao['optimal_value']) if self.solucao['optimal_value'] else None,
            'execution_time': float(self.solucao['execution_time']),
            'num_assignments': int(self.solucao['num_assignments']),
            'assignments': [
                {
                    'task': int(a['task']),
                    'resource': int(a['resource']),
                    'cost': float(a['cost'])
                }
                for a in self.solucao['assignments']
            ]
        }

        with open(filepath, 'w') as f:
            json.dump(exportable_solution, f, indent=2)

        print(f"Resultados exportados para: {filepath}")


def gerar_instancia_aleatoria(n: int, min_cost: int = 1, max_cost: int = 100, seed: Optional[int] = 42) -> np.ndarray:
    if seed is not None:
        np.random.seed(seed)
    return np.random.randint(min_cost, max_cost + 1, size=(n, n))


def executar_experimentos(sizes: List[int] = None, detailed_output: bool = False) -> List[Dict]:
    if sizes is None:
        sizes = [5, 10, 15, 20, 25, 30]

    results_list = []

    print(f"\n{'='*70}")
    print(f"{'EXPERIMENTOS - PROBLEMA DE ATRIBUIÇÃO':^70}")
    print(f"{'='*70}\n")

    for size in sizes:
        print(f"Processando instância {size}x{size}...", end=" ", flush=True)

        try:
            matriz_custos = gerar_instancia_aleatoria(size)

            pa = ProblemaAtribuicao(matriz_custos, nome_problema=f"Assignment_{size}x{size}")
            resultados = pa.resolver()

            results_list.append(resultados)

            if detailed_output:
                pa.imprimir_solucao(detailed=True)
            else:
                print(f"✓ Solução ótima encontrada em {resultados['execution_time']:.4f}s (Custo: {resultados['optimal_value']:.0f})")

        except Exception as e:
            print(f"✗ Erro: {str(e)}")
            results_list.append({
                'problem_size': size,
                'status': 'Error',
                'error': str(e),
                'execution_time': None
            })

    print(f"\n{'='*70}")
    print(f"{'RESUMO DOS EXPERIMENTOS':^70}")
    print(f"{'='*70}\n")

    summary_data = []
    for result in results_list:
        if result.get('status') != 'Error':
            summary_data.append({
                'Tamanho': f"{result['problem_size']}x{result['problem_size']}",
                'Status': result['status'],
                'Valor Objetivo': f"{result['optimal_value']:.0f}",
                'Tempo (s)': f"{result['execution_time']:.4f}"
            })
        else:
            summary_data.append({
                'Tamanho': f"{result['problem_size']}x{result['problem_size']}",
                'Status': 'Erro',
                'Valor Objetivo': 'N/A',
                'Tempo (s)': 'N/A'
            })

    df_summary = pd.DataFrame(summary_data)
    print(df_summary.to_string(index=False))
    print(f"{'='*70}\n")

    return results_list


if __name__ == "__main__":
    results = executar_experimentos(sizes=[5, 10, 15, 20, 25, 30], detailed_output=False)

    all_results = {'experiments': results, 'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')}

    with open('experimentos_assignment.json', 'w') as f:
        json.dump(all_results, f, indent=2)

    print(f"Todos os resultados foram salvos em 'experimentos_assignment.json'")