import pandas as pd

data = {
    "name": ["Abdur", "Rahman", "Bangladesh"],
    "age": [15,20,25],
    "city": ["abc", "def", "ghi"]
}

df = pd.DataFrame(data)
df.to_json("data/save/output.json", index=False)
# df.to_csv("data/save/output.csv", index=False)
# df.to_excel("data/save/output.xlsx", index=False)


# print(df)