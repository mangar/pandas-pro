import pandas as pd

df = pd.read_csv('../data/dados.csv')

print(df.groupby('Departamento').size())