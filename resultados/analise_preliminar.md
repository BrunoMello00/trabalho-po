# Análise Preliminar dos Resultados
**Data:** 29 de novembro de 2025
**Experimentos executados:** 5 instâncias (5x5 até 25x25) — resultados agregados conforme os experimentos

## Resultados Obtidos

| Tamanho | Status    | Valor Objetivo | Tempo (s) |
|---------|-----------|----------------|-----------|
| 5x5     | Optimal   | 104            | 0.0051    |
| 10x10   | Optimal   | 266            | 0.0069    |
| 15x15   | Optimal   | 406            | 0.0098    |
| 20x20   | Optimal   | 573            | 0.0135    |
| 25x25   | Optimal   | 700            | 0.0172    |

## Observações Importantes

### ✅ Pontos Positivos
1. **100% de Sucesso**: Todas as instâncias testadas foram resolvidas com solução ótima.
2. **Tempos muito baixos**: Execução em milissegundos para instâncias até 25x25.
3. **Implementação sólida**: Código modular (`AssignmentProblem`) e exportação de resultados pronta.

### 📊 Análise Rápida de Performance
- O comportamento de tempo observado é muito favorável para instâncias pequenas e médias; o solver CBC juntamente com a formulação ILP aproveita a estrutura do problema.
- A relaxação linear do PA tende a ser inteira, o que reduz o esforço do Branch & Cut.

### 🔍 Observações sobre os Valores Objetivo
- Os valores do custo total aumentam com o tamanho das instâncias, conforme esperado, mas dependem fortemente da matriz de custos gerada (instâncias aleatórias com seed fixo).

## Próximas Análises Recomendadas
1. Testar instâncias maiores (30x30, 50x50, 100x100) para avaliar limites práticos.
2. Executar comparação direta com Algoritmo Húngaro (benchmark).
3. Testar com instâncias reais (OR-Library, TSPLIB) e inserir resultados reais no relatório.
4. Gerar gráficos (Tempo × Tamanho) e incluir no relatório e slides.

## Itens de Apoio para o Relatório
- Exportar tabelas em CSV/Excel a partir de `experimentos_assignment.json`.
- Capturar gráficos com Matplotlib ou Excel para inclusão no PDF final.