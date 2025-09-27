import pandas as pd
from datetime import datetime


df = pd.read_csv('../data/dados_idade_nivel.csv')
# print(df)


# 1 - Remover colunas nulas
# df_limpo = df.dropna(subset=['UltimoAcesso'])
# print(df_limpo  )


valor_padrao = '01/01/1900 00:00:00'
df['UltimoAcesso'] = df['UltimoAcesso'].fillna(valor_padrao)

# print(df)

# 3 - Calculo de dias entre Ultimo acesso e hoje

df['UltimoAcesso'] = pd.to_datetime(df['UltimoAcesso'], format='%d/%m/%Y %H:%M:%S')
hoje = pd.to_datetime(datetime.today().strftime('%Y-%m-%d'))

df['DiasDesdeUltimoAcesso'] = (hoje - df['UltimoAcesso']).dt.days

print(df)



# 4 - Definição de status
df['Status'] = df['DiasDesdeUltimoAcesso'].apply(lambda x: 'Ativo' if x <= 90 else 'Inativo')

print(df)


df.to_csv('../data/dados_status.csv', index=False)





