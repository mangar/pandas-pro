import requests
import json
import pandas as pd



# 1 - API Call
response = requests.get('https://pydev.com.br/pandas-pro/data.json')
with open('data.json', 'w', encoding="utf-8") as f:
    json.dump(response.json(), f, ensure_ascii=False, indent=2)


# 2 - Convert JSON to CSV
df = pd.read_json('data.json')
df.to_csv('data.csv', index=False)


print(df)


