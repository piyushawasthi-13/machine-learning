import numpy as np
import pandas as pd 

df = pd.read_csv('../inputs/data.csv')

#Head $ tail

print(df.head()) #first 5 rows
print(df.head(10)) #first 10 rows
print(df.tail(3)) #last 3 rows 

#info - types and memory
print(df.info())

#Describe - statistics
print(df.describe())

#include non-numeric
print(df.describe(include='all'))

#shapes , dtypes , columns 
print(df.shape) #its define rows* col
print(df.dtypes) #type of each column
print(df.columns) #columns names list
print(df.index) #row index info

#unique and values counts
print(df['b'].unique()) #to get unique values
print(df['b'].value_counts())
print(df.memory_usage(deep=True))