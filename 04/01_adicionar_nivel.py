import pandas as pd
from datetime import datetime

#1 - Carregando os dados
df = pd.read_csv("../data/dados_idade.csv")

# print(df)


def calcular_nivel(idade):
    if idade < 18:
        return "Menor Aprendiz"
    elif idade < 30:
        return "Pleno"
    else:
        return "Senior"


dfNivel = df['IdadeAnos'].apply(lambda x: calcular_nivel(x))
# print(dfNivel)


# 2 Adicionar a coluna no DF original após a coluna IdadeAnos

pos = df.columns.get_loc("IdadeAnos")
df.insert(pos + 1, "Nivel", dfNivel)


# print(df)
df.to_csv("../data/dados_idade_nivel.csv")


df[ 'Nivel'] = df['Nivel'].apply(lambda x: f"{x.upper()}")
print(df)
df.to_csv("../data/dados_idade_nivel.csv", index=False)

