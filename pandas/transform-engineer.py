import numpy as np
import pandas as pd 

df = pd.read_csv('../inputs/data.csv')
print(df)

#============Apply , Map and Transform ============================

df['age_group'] = df['a'].apply(lambda x : 'Senior' if x>=30 else 'Adult')
print(df)

# 1. wwith custom function
def categorize(age):
    if age >=20 :
        return 'Senior'
    else:
        return 'Adult'
    
df['new_check'] = df['a'].apply(categorize)
print(df)

# 2. apply function to each row using axis = 1
df['full_info'] = df.apply(
    lambda row : f"{row['name']} and (age {row['age_group']})",axis=1
)
print(df)

# 3. Map() - element wise 
#Dict mapping

df['grade_num'] = df['age_group'].map(
    {'Adult':3,'Senior':4}
)
print(df)

#function mapping
df['doubled'] = df['grade_num'].apply(lambda x:x*2)
print(df)

# 4. apply map with whole dataframe
#apply to every cell (use .map() in pandas 2.1 +)
df[['grade_num','doubled']] = (
    df[['grade_num','doubled']]
    .map(lambda x: x * 3)
)
print(df)

# =============sorting and ranking=================
print(df.sort_values('grade_num',ascending=False))
print(df.sort_values(['grade_num','a'],ascending=[True,True])) #for sorting of multiple columns 
print(df.sort_values('date',na_position='last')) #all nan values will be the last one .

#====================sort by index=========================
print(df.sort_index(ascending=False))

#========================Rank by values=====================
df['salary_rank'] = df['a'].rank(
    method = 'dense',
    ascending=False
) #its giving a ranking value of column mentioned 
print(df)

#============================Binning and Discretization ================

df['age_group'] = pd.cut( #ye basically bins matlba range banant hai usko label deta hai fir columns ki values ke according wo labels dikhte hai .
    df['a'],
    bins = [0,18,35,60,100],
    labels = ['child','Young','Mid','Senior']
)
print(df)

# using qcut - data ko equal sized groups me divide krta hai . 
df['doubled'] = pd.qcut(
    df['salary_rank'],
    q=3, # salary rank ko divinde into 3 groups and add labels accordingly
    labels = ['Q1','Q2','Q3']
)
print(df)

#=====================Encoding for ML=================================
encoded = pd.get_dummies( #pd.get_dummies() categorical/text data ko numbers me convert karta hai.
    df,columns=['name','new_check'],
    drop_first=True #remove multicollinearly
)
print(encoded)

#Add labeling
df['name_primathon'] = df['name'].astype('category').cat.codes
print(df)

# =====================Feature Engineer===================================
# Derived Columns
df['bmi'] = df['salary_rank'] / (df['grade_num']/100)**2
print(df)
#Date feature Extraction
df['date-new']=pd.to_datetime(df['date'])
print(df)
df['year'] = df['date-new'].dt.year #now you can use month / dayeofweek/ quarter

# Lag and rolling features
df['prev_day_sales'] = df['salary_rank'].shift(1)
df['rank_5d_avg'] = df['salary_rank'].rolling(5).mean()
print(df)

# ====================Assign and pipe(chaiing) ==============================
# # method chaining pattern
# result_check = (
#     df.query('a > 20')
#     .assign(
#         tax = lambda x : x['salary_rank'] * 0.3,
#         net = lambda x : x['salary_rank'] - x['grade_num']*0.3
#     )
#     .sort_values('net',ascending=False)
#     .reset_index(drop=True)
# )

def result_check(df):
    return (
        df.query('a > 20')
        .assign(
            tax=lambda x: x['salary_rank'] * 0.3,
            net=lambda x: x['salary_rank'] - x['grade_num'] * 0.3
        )
        .sort_values('net', ascending=False)
        .reset_index(drop=True)
    )
    
#pipe() for custom functions

def add_metrics(df):
    df['a'] = pd.to_numeric(df['a'], errors='coerce')
    df['b'] = pd.to_numeric(df['b'], errors='coerce')

    df['b'] = df['b'].fillna(0)

    df['ratio'] = df['b'] / df['a']

    return df

result = df.pipe(add_metrics).pipe(result_check)
print(result[['a', 'b', 'ratio','name','a']])