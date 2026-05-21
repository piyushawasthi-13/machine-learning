#Missing Values and Detect Missing Values 
import numpy as np
import pandas as pd

df = pd.read_csv('../inputs/data.csv')
print(df)

#Detect Missing Values
print(df.isnull())  #isnull vs isna() are both same calling internally 
# print(df.isna())
print(df.isnull().sum())

#percentage missing 
print((df.isnull().sum()/len(df)*100).round(2))

#=====================Drop Missing Values==============================
print(df.dropna()) #  drop that row any NaN in row 
print(df.dropna(how='all')) #drop if only all values are NaN
print(df.dropna(subset=['date'])) #check only date column
print(df.dropna(thresh=3))     #“Sirf un rows ko rakho jisme kam se kam 3 non-NaN (filled) values ho” and delete if any rows has 3 nan values or more then delete it

#=====================Fill Missing Values===============================
print(df.fillna(0)) #fill the values of 0 with the nan values 
print(df['b'].fillna(df['a'].mean())) # fill the missing b column with a column average values . 
# print(df.fillna(method='bfill')) # har na values ko neeche ki value se fill kr deta hai or forward me upar se fill krta hai . 
print(df.fillna({'c':0,'b':'Unknown'})) #per column add default value where null . 

#==========================interpolation=============================
#linear interpolation (Great for time series) - interpolate() — ye basically smart filling technique hai 👇 
# temp = [10, None, None, 40]

# 👉 Interpolation ka logic:

# 10 se 40 tak gap hai
# Beech me 2 missing values hain
# To evenly divide karega
# [10, 20, 30, 40]

print("==coming")
print(df['b'].interpolate(limit_direction='both')) #forward + backward dono side se fill karega
# df['temp'].interpolate(method='time')  #Ye tab use hota hai jab: tumhara index datetime ho aur data irregular intervals pe ho
print(df['b'].interpolate(method='polynomial', order=2)) # its followed the polynomial curve - ]  Linear hota: 1 → 5 → 9 Polynomial (curve) ho sakta: 1 → 4 → 9

# $===========================================Duplicate====================================
print(df.head())
print(df.duplicated()) #check duplicate at row level and gives in boolean . 
print(df.duplicated(subset=['date'])) #check specific cols
print(df.duplicated().sum()) #count duplicates

# -------------remove duplicates---------------------
print(df.drop_duplicates())
print(df.drop_duplicates(subset=['date'],keep='last')) #keep define which rows we want to keep . 

# ================================Data Type conversion=======================================
# df['b'] = df['b'].fillna(0).astype(int) #it can be flaot / sst / category
print(df)

# Coerce errors -> NaN instead of crash
df['val'] = pd.to_numeric(df['b'], errors='coerce')
print(df)

# String -> Datetime
df['date'] = pd.to_datetime(df['date'])
df['date'] = pd.to_datetime(
    df['date'], format='%d/%m/%Y'
)

# =========================nullablle integer types===================
# Regular int can't hold NaN
# Use pandas nullable types:
s = pd.array([1, 2, None, 4], dtype=pd.Int64Dtype()) #int not allow NAN but int64 allow nan
print(s)
# [1, 2, <NA>, 4]

# ==============================string cleaning=================================
print(df['name'].str.strip()) #remove whitesspaces
print(df['name'].str.lower()) #convert into lower case
print(df['name'].str.upper()) #convert into upper case
print(df['name'].str.title()) #convert into Title Case
print(df['name'].str.len())  # string length 

#============================Find and replace ============================
print(df['name'].str.replace('piyush','New piyush'))
print(df['name'].str.replace(r'\w+','new',regex=True),"regex")
print(df['name'].str.contains('pi')) # give boolean if contains if not 
print(df['name'].str.startswith('p'))  #check with contains and also gives boolean and same with endswith

# ================================split and extract ================================= 
print(df['name'].str.split(' ',expand=True)) #split cols name with space
print(df['name'].str.extract(r'(\w+)\.com'))

#=========================rename and drop ==============================================
print(df.rename(columns={'name':'new_name'})) #rename the column
print(df.rename(columns=str.lower))  #all lower case

#bulk rename
df.columns = ['id','a','b','c','d','e','f']
print(df)
print(df.rename(index={0:'first',1:'second'})) #name the index of particular row

#------------------------------Drop columns and rows==================================
print(df.drop(columns = ['a'])) #remove columns
print(df.drop(index = [0,1])) #remove rows of index 0,1
print(df.drop(columns = 'd',errors = 'ignore')) #safe

#============================replace values============================
print(df.replace({'Smart':'Male','khushi':'Femal'})) #replace with values
print(df.replace(-999,np.nan))
print(df['a'].replace({'Smart':'A'})) #replace the value with particular column 