import pandas as pd

df = pd.read_excel("data/read/SampleSuperstore.xlsx")
# df = pd.read_excel("data/save/output.xlsx")

# print(df.info())
# print(df.describe())
# print(f"Shape : {df.shape}")
print(f"Column Names : {df.columns}")