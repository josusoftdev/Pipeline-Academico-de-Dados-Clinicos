# 🏥 Sistema de Limpeza e Qualidade de Dados Clínicos

Um pipeline completo e personalizável para diagnóstico, tratamento e análise de qualidade de dados em datasets clínicos.

## 📋 Características

- ✅ **Diagnóstico Automático**: Detecta valores ausentes, duplicatas, datas inválidas e valores fora da faixa
- 🛠️ **Tratamento Inteligente**: Limpeza com estratégias personalizáveis (mediana, moda, clipping)
- 📊 **Visualizações**: Gráficos comparativos com aparência profissional
- ⚙️ **Totalmente Personalizável**: Cores, nomes de ficheiros, mensagens, limites de validação
- 📁 **Múltiplas Saídas**: CSV limpo, relatório JSON e gráfico PNG

## 🚀 Instalação

### Pré-requisitos
- Python 3.7 ou superior
- pip (gestor de pacotes Python)

### Dependências

```bash
pip install pandas numpy matplotlib
```

## 📖 Como Usar

### Execução Básica

```bash
python atividades.py
```

### Personalização

O script oferece uma seção de configuração no topo do ficheiro `atividades.py` para ajustar todos os aspetos:

#### 1. **Tema e Cores**

```python
TEMA = {
    'titulo_principal': "🏥 SISTEMA DE LIMPEZA E QUALIDADE DE DADOS CLÍNICOS",
    'cor_fundo_grafico': '#f8f9fa',
    'cor_primaria': '#2E86AB',      # Cor principal do gráfico
    'cor_secundaria': '#A23B72',    # Cor secundária
    'cor_sucesso': '#06A77D',       # Cor de sucesso
    'cor_aviso': '#D74E09',         # Cor de aviso
    'fonte': 'sans-serif'
}
```

**Dicas de cores (códigos hexadecimais):**
- Azul profissional: `#1A73E8`
- Verde claro: `#34A853`
- Vermelho: `#EA4335`
- Roxo: `#7B2CBF`
- Laranja: `#FF6B35`

#### 2. **Nomes de Ficheiros**

```python
FICHEIROS = {
    'dataset_limpo': 'dataset_limpo.csv',        # Nome do CSV de saída
    'relatorio': 'relatorio_qualidade.json',     # Nome do relatório
    'grafico': 'comparacao_qualidade.png'        # Nome do gráfico
}
```

#### 3. **Mensagens Personalizadas**

```python
MENSAGENS = {
    'dataset_original': '📊 DATASET ORIGINAL',
    'atividade_1': '🔍 ATIVIDADE 1 — DIAGNÓSTICO DE QUALIDADE',
    'atividade_2': '🛠️ ATIVIDADE 2 — TRATAMENTO E LIMPEZA',
    'atividade_3': '⚙️ ATIVIDADE 3 — PIPELINE AVANÇADO',
    'resultado_final': '✅ RESULTADO FINAL',
    'arquivos_gerados': '📁 ARQUIVOS GERADOS'
}
```

#### 4. **Limites de Validação**

```python
LIMITES_VALIDACAO = {
    'idade_minima': 0,
    'idade_maxima': 130,
    'peso_minimo': 1,
    'peso_maximo': 300
}
```

## 📊 Estrutura do Pipeline

### ATIVIDADE 1 — Diagnóstico

Analisa problemas no dataset:
- ❌ Valores ausentes (nulos)
- ❌ Linhas duplicadas
- ❌ IDs duplicados
- ❌ Valores fora da faixa válida
- ❌ Datas inválidas

### ATIVIDADE 2 — Tratamento

Limpa e trata os dados:
- 🔧 Remove duplicatas por ID de paciente
- 🔧 Preenche valores ausentes com mediana (numéricos) ou moda (categóricos)
- 🔧 Normaliza valores inválidos (ex: "normal" em pressão)
- 🔧 Limita valores fora da faixa permitida

### ATIVIDADE 3 — Pipeline Avançado

Executa o tratamento completo e gera relatórios:
- 📈 Calcula score de qualidade (0-100)
- 💾 Salva dataset limpo em CSV
- 📋 Gera relatório JSON com estatísticas
- 📊 Cria gráfico comparativo visual

## 📊 Saídas

### 1. Dataset Limpo CSV
Ficheiro: `dataset_limpo.csv`
- Contém os dados tratados sem valores ausentes
- Pronto para análises posteriores

### 2. Relatório de Qualidade JSON
Ficheiro: `relatorio_qualidade.json`

```json
{
    "antes": {
        "linhas": 8,
        "nulos": 3,
        "duplicatas": 1
    },
    "depois": {
        "linhas": 7,
        "nulos": 0,
        "duplicatas": 0
    },
    "score": 100
}
```

### 3. Gráfico Comparativo PNG
Ficheiro: `comparacao_qualidade.png`
- Visualiza melhorias em:
  - Completude de dados (%)
  - Redução de duplicatas
  - Eliminação de outliers

## 🎨 Exemplos de Personalização

### Mudança de Tema para Dark Mode

```python
TEMA = {
    'titulo_principal': "🏥 SISTEMA DE DADOS CLÍNICOS - DARK",
    'cor_fundo_grafico': '#1a1a1a',
    'cor_primaria': '#00D9FF',
    'cor_secundaria': '#FF006E',
    'cor_sucesso': '#00F5A0',
    'cor_aviso': '#FF9500',
    'fonte': 'monospace'
}
```

### Mudança de Contexto (ex: Dados de Vendas)

```python
TEMA['titulo_principal'] = "💰 SISTEMA DE LIMPEZA DE DADOS DE VENDAS"

MENSAGENS = {
    'dataset_original': '📊 DADOS ORIGINAIS DE VENDAS',
    'atividade_1': '🔍 DIAGNÓSTICO DE VENDAS',
    'atividade_2': '🛠️ TRATAMENTO DE DADOS DE VENDAS',
    'atividade_3': '⚙️ PIPELINE DE QUALIDADE',
    'resultado_final': '✅ VENDAS LIMPAS E VALIDADAS',
    'arquivos_gerados': '📁 SAÍDAS GERADAS'
}

LIMITES_VALIDACAO = {
    'preco_minimo': 0.01,
    'preco_maximo': 999999,
    'quantidade_minima': 1,
    'quantidade_maxima': 100000
}
```

## 🔍 Interpretação de Resultados

| Score | Significado | Ação |
|-------|-------------|------|
| 90-100 | Excelente | Dados prontos para análise |
| 70-89 | Bom | Poucas correções necessárias |
| 50-69 | Regular | Requer tratamento adicional |
| <50 | Crítico | Revisão completa necessária |

## 💡 Dicas Profissionais

1. **Antes de personalizar**, execute uma vez para entender os dados
2. **Ajuste os limites** de validação conforme domínio de negócio
3. **Use cores contrastantes** para diferentes categorias de métricas
4. **Adicione emojis** nas mensagens para melhor legibilidade
5. **Documente as mudanças** para reproducibilidade

## 📝 Estrutura do Código

```
atividades.py
├── Configurações (TEMA, FICHEIROS, MENSAGENS, LIMITES_VALIDACAO)
├── Dados de Entrada
├── ATIVIDADE 1: Diagnóstico
├── ATIVIDADE 2: Tratamento
├── ATIVIDADE 3: Pipeline com Visualização
└── Processamento e Saídas
```

## 🐛 Troubleshooting

### Erro: "Módulo não encontrado pandas"
```bash
pip install pandas numpy matplotlib
```

### Gráfico não aparece
Verifique se tem uma janela gráfica disponível. Em servidores remotos, use:
```python
plt.savefig(...) # Já está configurado
# Comente plt.show() se não precisar da exibição interativa
```

### Valores incorretos após tratamento
Ajuste os `LIMITES_VALIDACAO` conforme os dados reais do seu domínio.

## 📞 Suporte

Para dúvidas sobre personalização, consulte a seção "Exemplos de Personalização" ou modifique as variáveis de configuração no topo do script.

---

**Versão:** 2.0 | **Última Atualização:** 2024 | **Status:** Ativo e Personalizável ✅
"# Pipeline-Acad-de-Dados-Cl-nicos" 
