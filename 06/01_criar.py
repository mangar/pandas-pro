import pandas as pd
import numpy as np  

df = pd.read_csv("../data/dados_status.csv")
# print(df)


df['SO'] = np.random.choice(['Windows', 'Linux', 'MacOS'], size=len(df))
df = df[['ID', 'SO']]

# print(df)


df.to_csv("../data/dados_so.csv", index=False)
