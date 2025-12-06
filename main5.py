import pandas as pd
df = pd.read_csv('data.csv')

# remove duplicates
df = df.drop_duplicates()
print(df.to_string())