import pandas as pd
df = pd.read_csv("data.csv")

# Selection by column
print(df["Date"].to_string())

# Selection by rows
print(df.iloc[1].to_string())
print(df.iloc[[0, 1, 2, 3]].to_string()) # print multi cols
#
print('\n\n\n')
df = pd.read_csv("data.csv", index_col = "CustomerName")
# set which col to use as the index
print(df.loc["David"])

# print only specific columns in a row
print("\n\n", df.loc["David", ["Product", "Date"]].to_string())
print("\n\n", df.iloc[0:6:2]) # df[0]... df[5], step = 2
print("\n\n", df.iloc[0:6:2, 0:3]) # only first 3 columns
