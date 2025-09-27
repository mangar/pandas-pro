import pandas as pd
import numpy as np  


df = pd.read_csv("../data/dados_status.csv")
dfSO = pd.read_csv("../data/dados_so.csv")

df_merged = pd.merge(df, dfSO, on='ID', how='inner')

# print(df_merged)

df_merged.to_csv("../data/dados_status_so.csv", index=False)