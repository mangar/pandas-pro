import pandas as pd

df = pd.read_csv("../data/dados_idade_nivel.csv")
# print(df)


print(df.groupby('Nivel').size())

dfSenior = df[ df[ 'Nivel'] == 'SENIOR' ]
dfSenior.to_csv("../data/dados_idade_nivel_senior.csv", index=False)

dfPleno = df[ df[ 'Nivel'] == 'PLENO' ]
dfPleno.to_csv("../data/dados_idade_nivel_pleno.csv", index=False)

dfMenor = df[ df[ 'Nivel'] == 'MENOR APRENDIZ' ]
dfMenor.to_csv("../data/dados_idade_nivel_menor.csv", index=False)


