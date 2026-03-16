import pandas as pd
import numpy as np
import json
import matplotlib.pyplot as plt
from matplotlib import rcParams

TEMA = {
    'titulo_principal': "🏥 SISTEMA DE LIMPEZA E QUALIDADE DE DADOS CLÍNICOS",
    'cor_fundo_grafico': '#f8f9fa',
    'cor_primaria': '#2E86AB',
    'cor_secundaria': '#A23B72',
    'cor_sucesso': '#06A77D',
    'cor_aviso': '#D74E09',
    'fonte': 'sans-serif'
}

FICHEIROS = {
    'dataset_limpo': 'dataset_limpo.csv',
    'relatorio': 'relatorio_qualidade.json',
    'grafico': 'comparacao_qualidade.png'
}

MENSAGENS = {
    'dataset_original': '📊 DATASET ORIGINAL',
    'atividade_1': '🔍 ATIVIDADE 1 — DIAGNÓSTICO DE QUALIDADE',
    'atividade_2': '🛠️ ATIVIDADE 2 — TRATAMENTO E LIMPEZA',
    'atividade_3': '⚙️ ATIVIDADE 3 — PIPELINE AVANÇADO',
    'resultado_final': '✅ RESULTADO FINAL',
    'arquivos_gerados': '📁 ARQUIVOS GERADOS'
}

LIMITES_VALIDACAO = {
    'idade_minima': 0,
    'idade_maxima': 130,
    'peso_minimo': 1,
    'peso_maximo': 300
}

rcParams['font.family'] = TEMA['fonte']
rcParams['figure.facecolor'] = TEMA['cor_fundo_grafico']
rcParams['axes.facecolor'] = TEMA['cor_fundo_grafico']

dados_clinica = {
    'paciente_id': [101, 102, 102, 103, 104, 105, 106, 107],
    'nome':  ['Maria Oliveira','Joao Santos','Joao Santos',
              'ANA COSTA', None, 'Pedro Lima','Carlos','Lucia'],
    'idade': [34, 45, 45, 29, 300, None, 52, 41],
    'peso_kg':[62.5,80.0,80.0,55.0,70.0,65.0,None,58.5],
    'pressao':['120/80','140/90','140/90','115/75',
               '130/85','normal','125/80','118/78'],
    'consulta':['2024-01-10','2024-02-15','2024-02-15',
                '2024-03-20','2024-13-01','2024-04-05',
                '2024-05-12','2024-06-18']
}

df_clinica = pd.DataFrame(dados_clinica)

print(f"\n{TEMA['titulo_principal']}\n")
print("="*80)
print(f"\n{MENSAGENS['dataset_original']}\n")
print(df_clinica)

print(f"\n{MENSAGENS['atividade_1']}\n")

relatorio = []

for col in df_clinica.columns:
    n = df_clinica[col].isnull().sum()
    if n > 0:
        relatorio.append([col, 'Valores ausentes', n])

dup = df_clinica.duplicated().sum()
if dup > 0:
    relatorio.append(['registro', 'Linhas duplicadas', dup])

dup_id = df_clinica['paciente_id'].duplicated().sum()
if dup_id > 0:
    relatorio.append(['paciente_id', 'IDs duplicados', dup_id])

idade_errada = ((df_clinica['idade'] > LIMITES_VALIDACAO['idade_maxima']) | 
                 (df_clinica['idade'] < LIMITES_VALIDACAO['idade_minima'])).sum()
if idade_errada > 0:
    relatorio.append(['idade', 'Idade fora da faixa', idade_errada])

datas = pd.to_datetime(df_clinica['consulta'], errors='coerce')
datas_invalidas = datas.isnull().sum()
if datas_invalidas > 0:
    relatorio.append(['consulta', 'Data inválida', datas_invalidas])

relatorio_df = pd.DataFrame(relatorio, columns=['Coluna','Problema','Quantidade'])

print(relatorio_df)

print(f"\n{MENSAGENS['atividade_2']}\n")

df_tratado = df_clinica.copy()

df_tratado['consulta_dt'] = pd.to_datetime(df_tratado['consulta'], errors='coerce')

df_tratado = (
    df_tratado.sort_values('consulta_dt', ascending=False)
    .drop_duplicates(subset=['paciente_id'], keep='first')
)

df_tratado['peso_kg'] = df_tratado['peso_kg'].fillna(df_tratado['peso_kg'].median())

moda_nome = df_tratado['nome'].mode()[0]
df_tratado['nome'] = df_tratado['nome'].fillna(moda_nome)

df_tratado['pressao'] = df_tratado['pressao'].replace('normal', np.nan)

df_tratado.loc[(df_tratado['idade'] < LIMITES_VALIDACAO['idade_minima']) | 
               (df_tratado['idade'] > LIMITES_VALIDACAO['idade_maxima']), 'idade'] = np.nan
df_tratado['idade'] = df_tratado['idade'].fillna(df_tratado['idade'].median())

df_tratado = df_tratado.dropna(subset=['consulta_dt'])

print("Dataset tratado:\n")
print(df_tratado)

print("\nVerificações finais:")
print("Duplicatas:", df_tratado.duplicated().sum())
print("Valores nulos:\n", df_tratado.isnull().sum())

print(f"\n{MENSAGENS['atividade_3']}\n")

def pipeline_avancado(df, config):

    df_original = df.copy()
    df = df.copy()
    relatorio = {}

    relatorio['antes'] = {
        'linhas': len(df),
        'nulos': int(df.isnull().sum().sum()),
        'duplicatas': int(df.duplicated().sum())
    }

    pk = config['chave_primaria']
    df = df.drop_duplicates(subset=[pk])

    for col, estrategia in config['estrategia_nulo'].items():

        if estrategia == 'mediana':
            df[col] = df[col].fillna(df[col].median())

        elif estrategia == 'moda':
            df[col] = df[col].fillna(df[col].mode()[0])

    for col, lim in config['limites'].items():
        df[col] = df[col].clip(lim['min'], lim['max'])

    relatorio['depois'] = {
        'linhas': len(df),
        'nulos': int(df.isnull().sum().sum()),
        'duplicatas': int(df.duplicated().sum())
    }

    score = 100
    score -= relatorio['depois']['nulos'] * 2
    score -= relatorio['depois']['duplicatas'] * 5
    relatorio['score'] = max(score, 0)

    df.to_csv(FICHEIROS['dataset_limpo'], index=False)

    with open(FICHEIROS['relatorio'], "w", encoding="utf-8") as f:
        json.dump(relatorio, f, indent=4, ensure_ascii=False)

    completude_antes = (df_original.notna().sum().sum() / df_original.size) * 100
    completude_depois = (df.notna().sum().sum() / df.size) * 100

    duplicatas_antes = df_original.duplicated().sum()
    duplicatas_depois = df.duplicated().sum()

    min_idade = config['limites']['idade']['min']
    max_idade = config['limites']['idade']['max']

    outliers_antes = ((df_original['idade'] < min_idade) | (df_original['idade'] > max_idade)).sum()
    outliers_depois = ((df['idade'] < min_idade) | (df['idade'] > max_idade)).sum()

    dados_plot = {
        "Antes": [completude_antes, duplicatas_antes, outliers_antes],
        "Depois": [completude_depois, duplicatas_depois, outliers_depois]
    }

    labels = ["Completude (%)", "Duplicatas", "Outliers"]

    df_plot = pd.DataFrame(dados_plot, index=labels)
    
    ax = df_plot.T.plot(
        kind="bar", 
        figsize=(12, 7),
        color=[TEMA['cor_primaria'], TEMA['cor_secundaria'], TEMA['cor_aviso']],
        width=0.7,
        edgecolor='black',
        linewidth=1.5
    )

    plt.title("📈 Comparação de Qualidade de Dados", fontsize=16, fontweight='bold', pad=20)
    plt.ylabel("Valor", fontsize=12, fontweight='bold')
    plt.xlabel("Estado do Dataset", fontsize=12, fontweight='bold')
    plt.xticks(rotation=0, fontsize=11)
    plt.yticks(fontsize=10)

    ax.legend(fontsize=11, framealpha=0.95, shadow=True)
    
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    plt.savefig(FICHEIROS['grafico'], dpi=300, bbox_inches='tight', facecolor=TEMA['cor_fundo_grafico'])
    plt.show()

    return df, relatorio


config = {
    'chave_primaria': 'paciente_id',
    'limites': {
        'idade': {
            'min': LIMITES_VALIDACAO['idade_minima'], 
            'max': LIMITES_VALIDACAO['idade_maxima']
        },
        'peso_kg': {
            'min': LIMITES_VALIDACAO['peso_minimo'], 
            'max': LIMITES_VALIDACAO['peso_maximo']
        }
    },
    'estrategia_nulo': {
        'peso_kg': 'mediana',
        'nome': 'moda',
        'idade': 'mediana'
    }
}

df_resultado, relatorio_final = pipeline_avancado(df_clinica, config)

print(f"\n{MENSAGENS['resultado_final']}")
print("="*80)
print(relatorio_final)

print(f"\n{MENSAGENS['arquivos_gerados']}")
print("="*80)
for chave, ficheiro in FICHEIROS.items():
    print(f"✓ {ficheiro}")