#Selection and Indexing
import numpy as np
import pandas as pd

#single column - series
df = pd.read_json('../inputs/data.json')
ages = df['age']
print(type(ages))

#mltiple columns --> DataFrame
subset = df[['name','age']]
print(type(subset))

#.loc  -- select by row label
df = df.set_index('id')
print(df.loc[2:4])

#select row columns - .loc[row, column]
df1 = df.set_index('name')
print(df1.loc['Piyush','age'])  #single value
print(df1.loc['Piyush':'Rahul',['age','city']])

#conditional selection with .loc
print(df.loc[df['age']>25,['name','age']])

#.loc position-based
print("-----------loc position based---------")
#select by integer position
print(df.iloc[0]) #first row
print(df.iloc[-1]) #last row
print(df.iloc[0:3]) #first 3 row

#Fast single value - .at , .iat 
#label based (faster than .loc for single)

df.at[1,'name'] = 'Piyush-up' #update name
print(df.at[1,'name'])
print(df.iat[-1, 3]) #fetch row * column

#position base
print(df.iat[0,0])

#Boolean Condition Indexing
#single condition
print(df[df['age']>26]) #all rows where age > 26

#multiple conditions 
print(df[(df['age'] > 23) & (df['marks'] == 90)])

#not use
print(df[~(df['age']>23)]) #al rows where age > 30

#isin() for membership
cities = ['Mumbai', 'Delhi','Banglore']
print(df[df['city'].isin(cities)])

#.query() - string expression
print(df.query('age > 24 and city == "Delhi"'))

#with variables
main_age = 2
print(df.query('age > @main_age'))

#where and masking
print(df[['age','name']].where(df['age']>20))
