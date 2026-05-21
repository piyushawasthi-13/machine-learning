import numpy as np
import pandas as pd 

#read from csv
df = pd.read_csv('../inputs/data.csv')
print(df.head())

#parameters
df = pd.read_csv(
    '../inputs/data.csv',
    sep = ',', #columns ko seperate krta hai 
    header=0, #row for column name 
    names = ['id','ab','bc','cd','date'], #custom column name
    index_col='id', #set index
    usecols=['id','ab','bc','date'] , #load only these
    dtype = {'ab':str}, #force types
    parse_dates=['date'], #parse as datetime
    na_values=['NA','?'], #treat as NA
    nrows = 100 , #read ffirst N rows 
    skiprows=[1,3], #skip these rows 
    encoding= 'utf-8' #file encoding
)
print(df.head())

#Chunking Reading (large files)
chunks = pd.read_csv('../inputs/data.csv',chunksize=3000)
result = pd.DataFrame()

for chunk in chunks:
    filtered = chunk[chunk['b']>300]
    result = pd.concat([result,filtered])
print(result)

#read the json
df = pd.read_json('../inputs/data.json',orient='columns') #column wise data
print(df.head())

#writing CSV 
df.to_csv('../inputs/output.csv',index=False)
#with options 
#sep = means coliumns ke beech kya seprator use hoga  
#\t - tab speace
df.to_csv('../inputs/output-2.csv',sep = '\t',header=True,columns=['name','age'],encoding='utf-8')

#writing excel 
df.to_excel('../inputs/output.xlsx',index=False,sheet_name='data')

#multiple sheet
with pd.ExcelWriter('../inputs/input.xlsx') as writer:
    df.to_excel(writer,sheet_name='Sales')