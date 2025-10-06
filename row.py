import pandas as pd

df = pd.read_json("data/read/sample_Data.json")

# print(df.head(10))
print(df.tail(3))

# default head/tail return 5 row