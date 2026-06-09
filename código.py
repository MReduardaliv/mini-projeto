# Importa a biblioteca pandas para manipulação de dados
import pandas as pd

# Lê o arquivo CSV separado por ponto e vírgula
df = pd.read_csv("BaseVarejo.csv", sep= ";")

# Percorre cada coluna e imprime a quantidade de valores únicos
for coluna in df.columns:
    print(coluna, ":", df[coluna].nunique())

# Imprime os valores únicos da coluna CL_FHL (faixa de renda)
print(df["CL_FHL"].unique())

# Imprime estatísticas descritivas da coluna CL_FHL
print(df["CL_FHL"].describe())

# Imprime o valor mais frequente (moda) da coluna CL_FHL
print("Moda:", df["CL_FHL"].mode()[0])

# Conta a quantidade de compras por gênero do cliente
compras_genero = df.groupby("CL_GENERO")["CL_ID"].count()
print(compras_genero)

# Conta a quantidade de compras por gênero e categoria de produto
categoria_genero = df.groupby(["CL_GENERO", "PR_CAT"])["CL_ID"].count()
print(categoria_genero)

# Verifica e imprime a quantidade de valores nulos por coluna
print(df.isnull().sum())
