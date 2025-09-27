import pandas as pd

df = pd.read_csv('../data/dados.csv')
print(df[ df['Departamento'] == 'Recursos Humanos' ])
