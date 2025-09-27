import pandas as pd
from datetime import datetime

df = pd.read_csv('../data/dados.csv')

dfDataNascimento = pd.to_datetime(df['DataNascimento'], format='%d/%m/%Y')

print(dfDataNascimento)

# print(dfDataNascimento.dt.year)
