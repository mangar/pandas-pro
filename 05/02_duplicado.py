import pandas as pd

df = pd.read_csv('../data/dados_status.csv')


# 1 - Identificando a linha duplicada
df['LinhaDuplicada'] = df.duplicated()


# 2 - Identificar um valor duplicado específico em uma coluna
df['StatusDuplicado'] = df.duplicated(subset=['Status'])


print(df)


