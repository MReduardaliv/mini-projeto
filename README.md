# Mini Projeto - Análise de Dados de Varejo

Análise exploratória de dados de transações de varejo/supermercado, utilizando um dataset com mais de 830.000 registros de compras de clientes.

## Tecnologias

- **Python** 3.12.0
- **pandas** 3.0.3

## Estrutura do Projeto

```
mini projeto/
├── .venv/              # Ambiente virtual Python
├── BaseVarejo.csv      # Dataset (~46.5 MB, 830.000+ registros)
└── código.py           # Script principal de análise
```

## Instalação e Execução

```bash
# Ativar o ambiente virtual
.venv\Scripts\activate

# Executar o script
python código.py
```

### Configuração do zero

```bash
python -m venv .venv
.venv\Scripts\activate
pip install pandas
python código.py
```

## Funcionalidades

O script realiza as seguintes análises:

1. Contagem de valores únicos por coluna
2. Análise da coluna de faixa de renda (`CL_FHL`):
   - Valores únicos
   - Estatísticas descritivas
   - Moda
3. Agrupamento de compras por gênero do cliente
4. Agrupamento de compras por gênero e categoria de produto
5. Verificação de valores nulos por coluna

## Dataset

O arquivo `BaseVarejo.csv` contém as seguintes colunas:

| Coluna | Descrição |
|--------|-----------|
| `DATA` | Data da transação (DD/MM/AAAA) |
| `CO_ID` | ID da empresa/loja |
| `CL_ID` | ID do cliente |
| `CL_GENERO` | Gênero do cliente (M/F) |
| `CL_EC` | Categoria econômica do cliente |
| `CL_FHL` | Faixa de renda do cliente |
| `CL_SEG` | Segmento do cliente |
| `PR_ID` | ID do produto |
| `PR_CAT` | Categoria do produto (ALIMENTOS, BEBIDAS, HIGIENE, LIMPEZA, etc.) |
| `PR_NOME` | Nome do produto |

## Notas

- O script imprime os resultados no console; não gera arquivos, gráficos ou relatórios.
- O nome do script contém caracteres acentuados (`código.py`). Certifique-se de que seu terminal/IDE suporta codificação UTF-8.
- O dataset possui colunas extras vazias devido a delimitadores finais no CSV. São inofensivas, mas podem ser removidas se necessário.
