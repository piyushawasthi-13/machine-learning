#----------------------------series-------------------
#create from list 
import pandas as pd
import numpy as np

s_series = pd.Series([10,20,30,40],name = 'marks')
print(s_series)

#create with custom index
s_cus = pd.Series([1,2,4,5],index=['a','b','c','d'],name = 'prices')
print(s_cus)

#create from dictonary 
d = {'apples':3,'banana':5,'orange':2}
s = pd.Series(d)
print(d)

#series properties 
print(s.index) #to show the indexes 
print(s.values) # to show the series values 
print(s.dtype) #int64
print(s_series.shape) # to show count values in the list (4,)
print(s_series.size) # count of values it has .
print(s_series.name)

#Vectorized Operator 
print(s_series + 5) #Adding 5 in the s_series in each value 
print(s_series * 2) # multiply with 2 in the series in each value 
print(s_series > 15) # give the boolean value which met with conditions . 

#Boolean masking
s_bool = pd.Series([10,20,30,40,50])
filtered = s_bool[s_bool > 25]
print(filtered)

#DataFrame - 2D Labeled Table 
#difference between series and dataframe - series - 1D , single column , same tye and dataframe - 2D , multiple column , different column - different type 
df1 = pd.DataFrame({'name':['Alice','bob','charlie'],
                   'Age' : [20,30,50],
                   'Salary' : [4000,5000,6000]
                   })
print(df1)

#create from list of dict 
data = [{'name':'Alice', 'age': 25}, {'name':'Piyush','age':25},{'name':'Ayush','age':39}]
print(pd.DataFrame(data))

#create from numpy array
arr = np.array([[1,2,3],[4,5,6],[7,8,9]])
df = pd.DataFrame(arr,columns=['A','B','C'],index=['row1','row2','row3'])
print(df)

#Dataframe Properties
print((df.shape)) #share of dataframe of rows * column 
print(df.columns) #show the columns
print(df.index)
print(df.dtypes) #show the type of columns . 
print(df.values) #show the values of DF 

#Add and delete columns 
#Add column 
df1['bonus'] = [5000,6000,80000]
df1['tax'] = df1['Salary'] * 0.3
print(df1)
#Delete Column
df1 = df1.drop(columns=['tax'])
print(df1)
#or
del df1['bonus']

#set a column as index
df = df1.set_index('name')
print(df.loc['Alice'])


#reset back to default 
df1 = df.reset_index()
print(df1)

#Index Objects 

#rangeindex(default)
df_new = pd.DataFrame({'a':[1,2,3]})
print(df_new.index)

#custom index 
df_new.index  = ['x','y','z']
print(df_new.loc['x'])