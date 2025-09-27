import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('../data/dados_status.csv')

# 1 - Grafico no formato de pizza

print(df['Status'].value_counts())

df['Status'].value_counts().plot.pie(autopct='%1.1f%%', legend=True)

plt.ylabel('')  # Remove o label do eixo y
plt.title('Distribuição de Status de Usuários')
plt.savefig('./status_distribuicao_pie.png')
plt.close()



# 2 - Grafico de barras


df['Status'].value_counts().plot(kind='bar', color='skyblue')
plt.xlabel('Status')
plt.ylabel('Contagem')
plt.title('Distribuição de Status de Usuários')
plt.savefig('./status_distribuicao_bar.png')
plt.close()




