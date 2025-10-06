import pandas as pd

df = pd.read_excel("data/read/SampleSuperstore.xlsx")

# single_column = df['Sales'] #single column return a series of dataframe
# multiple_column = df[["Sales","Quantity"]] #sub set

# filterd = df[df["Sales"] > 2000] # a single condition
filterd = df[(df["Sales"] < 2000) & (df["Sales"] > 1500)] # any multiple condition

print(filterd)
# print(df)