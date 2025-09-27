import pandas as pd

df = pd.read_csv('../data/dados.csv')
print(df[['ID', 'Nome']])



