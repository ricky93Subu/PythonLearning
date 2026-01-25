import pandas as pd

""" This demonstrates creating a simple pandas DataFrame from a dictionary. """
data = { 'Name': ['Alice', 'Bob', 'Charlie', 'David'], 'AGE': [24, 30, 22, 35] }
df = pd.DataFrame(data)
print(df)

print ("\n ------------------- \n")

""" This demonstrates creating a simple pandas DataFrame from a Lists. """
data_lists = [ ['Alice', 24], ['Bob', 30], ['Charlie', 22], ['David', 35] ]
df_lists = pd.DataFrame(data_lists, columns=['Name', 'AGE'])
print(df_lists)

print ("\n ------------------- \n")

print ("Dictionary DataFrame Info:",df.dtypes)
print ("Dictionary DataFrame Dimension:",df.ndim)

import chardet 

with open("swiggy.csv", "rb") as f: 
    result = chardet.detect(f.read(10000)) # sample first 10k bytes print(result) 
    df = pd.read_csv("swiggy.csv", encoding=result["encoding"])
print(df.head())
#print(df.dtypes)
#print(df.ndim)
#print(df.shape)
#print(df.columns)
#print(df.describe())
#print(df.info())
print(df.loc[(df['Delivery time'] > 59)])

print(df.iloc[0:100, 0::])

df.info