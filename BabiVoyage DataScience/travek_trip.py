from ast import operator
import pandas as pd
import operator as op
from operator import sub

df = pd.read_csv("Travel details dataset.csv")
print("Original DataFrame:")
print(df)



df.head()
df.info()
df.describe()

duplicates = df.duplicated()
print("\nDuplicates in DataFrame:")
print(df[duplicates])

df_isnull = df.isnull()
print("\nNull values in DataFrame:")
print(df_isnull)

df_no_isnull=df.dropna()
print("\nDataFrame after dropping rows with null values:")
print(df_no_isnull)







