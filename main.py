import pandas as pd

print(pd.__version__)
#######################################################
# series

#######################################################
data = [100, 102, 104, 230, 350]
series = pd.Series(data)


#######################################################
# Part (1). Custom index, loc, iloc
series1 = pd.Series(data, index = ['a', 'b', 'c', 'd', 'e'])
print(series1)
series1.loc["a"] = 200
series1.iloc[0] = 300
print(series1.loc["a"])


#######################################################
print(series1[series1 >= 200])
# add conditions in []

# now with dictionaries
calories = {"Day 1": 1750, "Day 2": 2100, "Day 3": 1700}
series = pd.Series(calories)
# do not pass index; pd will automatically use dic key
print(series[series > 2000])
series.loc["Day 3"] += 1000
print(series[series > 2000])

#######################################################
# Part 2. Data Frames (DF)
data= {"Iron Blood": ["fdg mama", "hutten", "bsm"], 
       "Height(cm)": [205, 183, 178]
}

df = pd.DataFrame(data, index = ["Shipgirl 1", "Shipgirl 2", "Shipgirl 3"])
print(df)
print(df.loc["Shipgirl 1"])
#######################################################
# add a new column
df["Position"] = ["Mommy", "partner1", "partner2"]
print(df)

# add a new row by concatenate a new df
new_row = pd.DataFrame([{"Iron Blood": "tiritipz", "Height(cm)": 180, "Position": "partner3"}, 
                        {"Iron Blood": "Eugen", "Height(cm)": 174, "Position": "partner4"}], index = ["Shipgirl 4", "Shipgirl 5"])
df = pd.concat([df, new_row])
print('\n\n', df)