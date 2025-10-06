import pandas as pd

df = pd.read_csv("data/read/sales_data_sample.csv", encoding="latin1")#utf-8
# df = pd.read_json("data/read/sample_Data.json")
# df = pd.read_excel("data/read/SampleSuperstore.xlsx")

print(df)

#if you read from google cloude or other cloude storage use (gcsfs) library