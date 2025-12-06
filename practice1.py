# Let the user enter the name of the customer
# then return thepurchase info of that customer
# return "Not Found" if the given customer is not 
# on the list

import pandas as pd
df = pd.read_csv("data.csv", index_col = "CustomerName")

#name = input("Please enter your name: ")
name = "Frank"

#if name in df.index:
    #print(df.loc[name])
#else:
    #print("Error. Your name is not on the user list. ")

##print("\n\n", df.loc[name, ["Quantity", "PricePerUnit"]])

##df["TotalPrice"] = df["Quantity"] * df["PricePerUnit"]
#print(df.to_string())
# keep working on:
# .gorupby(), .sum() 函数

### or ###  use list operations
quantList = df['Quantity'].tolist()
priceList = df['PricePerUnit'].tolist()
n = len(quantList)
totList = [quantList[i] * priceList[i] for i in range(n)]
df['TotalPrice'] = totList
##rint(df.to_string())

# Sort by 'Date' in ascending order (oldest to newest)
df_date = df.sort_values(by='Date', ascending=True)
##print("\n\n", df_date.to_string())

df_name = df.sort_values(by = 'TotalPrice', ascending = True)

#p#rint(df_name.to_string())

##df.info() # = df.columns

# Sort by 'PricePerUnit' in descending order (most expensive first)
# df_sorted_price = df.sort_values(by='PricePerUnit', ascending=False)

'''newCustomer = {'ID': 1111, 'Product': 'phone', 
               'Quantity': 10, 'PricePerUnit': 3000, 
               'Date': "2024-10-05", 'Status': 'Received',
               'TotalPrice': 30000}
newdf = pd.DataFrame([newCustomer])
newdf['Date'] = pd.to_datetime(newdf['Date'])
df = pd.concat([df, newdf], ignore_index = True)'''

'''
newCustomer = {'ID': 1111, 'Product': 'phone', 
               'Quantity': 10, 'PricePerUnit': 3000, 
               'Date': "2024-10-05", 'Status': 'Received',
               'TotalPrice': 30000}

df.loc['Juncheng'] = newCustomer
df = df.sort_values(by = 'TotalPrice', ascending = True)
print(df.to_string())'''

print("\n\n")

user_name = input("Please enter your name: ")
info_list = ["ID", "Product", "Quantity", "PricePerUnit", "Date", "Status"]
new_item = {}
for x in info_list:
    val = input(f"Please enter your {x} :")
    new_item[x] = val
new_item["TotalPrice"] = int(new_item["Quantity"]) * float(new_item["PricePerUnit"])

df.loc[user_name] = new_item
print(df.to_string())


name = input("Enter the username you want to search: ")
try:
    print(df.loc[name].to_string())
except Exception as e:
    print("User not found.")
