import json
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parents[1]
CANDIDATOS = [RAIZ / 'experimentos_assignment.json', RAIZ / 'resultados' / 'experimentos_assignment.json']


def encontrar_json():
    for p in CANDIDATOS:
        if p.exists():
            return p
    return None


def carregar_dados(caminho: Path):
    with open(caminho, 'r', encoding='utf-8') as f:
        data = json.load(f)
    if isinstance(data, dict) and 'experiments' in data:
        registros = data['experiments']
    elif isinstance(data, list):
        registros = data
    else:
        for v in data.values():
            if isinstance(v, list):
                registros = v
                break
        else:
            raise ValueError('Formato JSON de experimentos não reconhecido')
    return registros


def normalizar_registro(r):
    size = r.get('problem_size')
    if size is None:
        pname = r.get('problem_name', '')
        import re
        m = re.search(r"(\d+)x(\d+)", pname)
        if m:
            size = int(m.group(1))
    if size is None:
        t = r.get('Tamanho')
        if isinstance(t, str) and 'x' in t:
            size = int(t.split('x')[0])
    val = r.get('optimal_value')
    if val is None:
        val = r.get('objective_value') or r.get('Valor Objetivo')
    t = r.get('execution_time')
    if t is None:
        t = r.get('Tempo (s)') or r.get('Tempo')
    try:
        size = int(size) if size is not None else None
    except Exception:
        size = None
    try:
        val = float(val) if val is not None else None
    except Exception:
        val = None
    try:
        t = float(t) if t is not None else None
    except Exception:
        t = None
    return {'size': size, 'optimal_value': val, 'time': t}


def construir_dataframe(registros):
    linhas = [normalizar_registro(r) for r in registros]
    df = pd.DataFrame(linhas)
    df = df.dropna(subset=['size']).sort_values('size')
    return df


def garantir_diretorio(p: Path):
    p.mkdir(parents=True, exist_ok=True)


def plotar_tempo_vs_tamanho(df: pd.DataFrame, caminho_saida: Path):
    plt.figure(figsize=(8,5))
    plt.plot(df['size'], df['time'], marker='o')
    plt.xlabel('Tamanho (n)')
    plt.ylabel('Tempo de execução (s)')
    plt.title('Tempo de execução vs Tamanho da instância')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(caminho_saida)
    plt.close()


def plotar_custo_vs_tamanho(df: pd.DataFrame, caminho_saida: Path):
    plt.figure(figsize=(8,5))
    plt.plot(df['size'], df['optimal_value'], marker='o', color='C1')
    plt.xlabel('Tamanho (n)')
    plt.ylabel('Valor ótimo (custo)')
    plt.title('Valor ótimo vs Tamanho da instância')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(caminho_saida)
    plt.close()


def principal():
    json_path = encontrar_json()
    if json_path is None:
        print('Arquivo de experimentos não encontrado. Procure por "experimentos_assignment.json" na raiz ou em resultados/.')
        return 1
    print(f'Carregando dados de: {json_path}')
    registros = carregar_dados(json_path)
    df = construir_dataframe(registros)
    if df.empty:
        print('Nenhum registro válido encontrado no JSON.')
        return 1
    out_dir = RAIZ / 'resultados' / 'plots'
    garantir_diretorio(out_dir)
    time_path = out_dir / 'time_vs_size.png'
    cost_path = out_dir / 'cost_vs_size.png'
    plotar_tempo_vs_tamanho(df, time_path)
    plotar_custo_vs_tamanho(df, cost_path)
    print('Gráficos gerados:')
    print(f' - {time_path}')
    print(f' - {cost_path}')
    return 0


if __name__ == '__main__':
    raise SystemExit(principal())
