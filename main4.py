import pandas as pd
df = pd.read_csv('data.csv', index_col = 'CustomerName')

# filter
# create a new data frame
df['TotalPrice'] = df['Quantity'] * df['PricePerUnit']
print(df.to_string())

expensive_order = df[df['TotalPrice'] >= 5000]
print('\n\n', expensive_order.to_string())

costly_units = df[(df['TotalPrice'] >= 1000) & (df['Quantity'] == 1)]
# must use bitwise operators here: and = &, or = |, not = -
# put each conditions in bracket
## print('\n\n', costly_units.to_string())

# aggregate
# reduce a set of data into one single value

# aggregate for whole df
print(df.mean(numeric_only = True)) # = only, == is wrong:()
print(df.sum(numeric_only = True)) 
# aggregate functions contain min, max, count as well
print(df.count()) # count returns # of non-null values

# aggregate for single df
print(f"# of different quantities: {df['Quantity'].nunique()}")
# .nunique() counts the number of different values

# groupby
group = df.groupby('Quantity') # return an object grouped by Quantity
print(group['TotalPrice'].count())

print('\n', df.to_string())

# data cleaning
df = df.drop(columns = ['ID']) # remove a column 
df = df.dropna(subset = ['Quantity']) # drop any rows that are missing Type2
df = df.fillna({'Quantity': 'None'}) # replace all NaN in col 'Quantity' to None
df['Quantity'] = df['Quantity'].replace({'Grass': 'GRASS', 'Fire': 'FIRE'})
# replace all occurrence of 'Grass' in col Quantity to 'GRASS', 'Fire' to 'FIRE'
df['Product'] = df['Product'].str.lower() # convert to lower case

df['Legandary'] = df['Lengendary'].astype(bool) # forced type cast
 