# Relatório Técnico — Problema de Atribuição

**Disciplina:** Pesquisa Operacional · **Data:** 29/11/2025
**Integrante:** Bruno Mello

---

## 1. Introdução (resumo)

O Problema de Atribuição busca alocar n tarefas a n recursos minimizando o custo total, sujeito às restrições de que cada tarefa e cada recurso participem exatamente uma vez. Usamos modelagem inteira (PuLP + CBC) sobre matrizes de custo geradas sinteticamente para avaliar desempenho prático.

# Relatório Técnico — Problema de Atribuição

**Disciplina:** Pesquisa Operacional · **Data:** 29/11/2025
**Integrante:** Bruno Mello

---

## 1. Introdução (resumo)

O Problema de Atribuição busca alocar n tarefas a n recursos, minimizando o custo total. Cada tarefa e cada recurso são usados exatamente uma vez. Usamos modelagem inteira (PuLP + CBC) sobre matrizes de custo geradas sinteticamente para avaliar desempenho prático.

## 2. Metodologia (breve)

- Implementação: `codigo/assignment_solver.py` (classe `AssignmentProblem`).
- Solver: CBC via PuLP; linguagem: Python 3.x; bibliotecas: NumPy, Pandas, Matplotlib.
- Instâncias: matrizes n×n geradas aleatoriamente (seed=42) para tamanhos entre 5 e 50.

## 3. Resultados (resumo)

Experimentos relevantes (instâncias geradas aleatoriamente — seed=42):

| Tamanho | Status  | Valor Objetivo | Tempo (s) |
|:-------:|:-------:|:--------------:|:---------:|
| 5x5     | Optimal | 104            | 0.0051    |
| 10x10   | Optimal | 266            | 0.0069    |
| 15x15   | Optimal | 406            | 0.0098    |
| 20x20   | Optimal | 573            | 0.0135    |
| 25x25   | Optimal | 700            | 0.0172    |
| 30x30   | Optimal | 133            | 0.1747    |
| 40x40   | Optimal | 150            | 0.0838    |
| 50x50   | Optimal | 161            | 0.1235    |

Observações: todos os casos testados retornaram solução ótima; tempos permanecem baixos para os tamanhos testados.

## 4. Figuras

Tempo de execução vs Tamanho:

![Tempo de execução vs Tamanho](../resultados/plots/time_vs_size.png)

Valor ótimo (custo) vs Tamanho:

![Valor ótimo vs Tamanho](../resultados/plots/cost_vs_size.png)

Se necessário, regenere os gráficos com:

```powershell
python .\codigo\generate_graphs.py
```

## 5. Conclusões (curtas)

- A formulação via programação linear inteira (PuLP + CBC) resolve eficientemente instâncias até 50×50 e provavelmente escalaria até algumas centenas, dependendo do hardware.
- Limitações: as instâncias são sintéticas; a análise de variância entre seeds e a comparação com algoritmos polinomiais (p.ex. Hungarian) são trabalhos futuros óbvios.

## 6. Referências (selecionadas)

Kuhn, H. W. (1955). The Hungarian method for the assignment problem.

Hillier, F. S., & Lieberman, G. J. (2015). Introduction to Operations Research.

PuLP documentation: https://coin-or.github.io/pulp/

---
