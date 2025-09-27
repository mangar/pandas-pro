import pandas as pd
from datetime import datetime

df = pd.read_csv('../data/dados.csv')


hoje = pd.to_datetime(datetime.today().strftime('%Y-%m-%d'))


def calcula_idade(_data_nasc, data_ref):
    data_nasc = pd.to_datetime(_data_nasc, format='%d/%m/%Y')
    idade = data_ref.year - data_nasc.year

    # if (data_ref.month, data_ref.day) < (_data_nasc.month, _data_nasc.day):
    #     idade -= 1

    return idade

dfIdadeAnos = df['DataNascimento'].apply(lambda x: calcula_idade(x, hoje))

print(dfIdadeAnos)


# 3 - Adicionar coluna calculada

pos = df.columns.get_loc('DataNascimento') + 1

df.insert(pos, 'IdadeAnos', dfIdadeAnos)

print(df)


df.to_csv('../data/dados_idade.csv', index=False)
