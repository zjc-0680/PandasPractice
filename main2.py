import pandas as pd

#################################################
# import csv and json files
df = pd.read_csv("data.csv")
print(df)
# print(df.to_string()) # no truncate version


df = pd.read_json("data.json")
print(df.to_string())