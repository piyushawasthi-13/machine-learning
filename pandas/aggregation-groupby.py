import numpy as np
import pandas as pd

df = pd.read_csv('../inputs/data.csv')
print(df)

#==============================Basic Aggregation=======================================
print(pd.to_numeric(df['b'],errors='coerce').fillna(0).sum())
# print(df['a']) #can do mean() / meadium() / std() / min() / max() / count() / unique()

#Multiple aggregation at once
print(df.select_dtypes(include='number').agg(['mean', 'sum', 'std', 'median','count']))

df['b'] = pd.to_numeric(df['b'], errors='coerce')

# per column different aggs
print(
    df.select_dtypes(include='number').agg({
        'b': ['mean', 'max'],
        'a': ['min', 'max', 'count']
    })
)
# ================================Group By ===split Apply combine ========================

#Basic Groupby
g = df.groupby('a')
print(df)
print(g.groups)
print(g.mean(numeric_only=True),"mean") #mean of each numeric col
print(g.sum(numeric_only=True))

#===================================multi-column groupby====================================

print(df.groupby(['name','a','b'])['a'].mean(numeric_only=True))  #multi-column group by

#custom aggregation
print(df.select_dtypes(include = 'number').groupby('a').agg({
    'b' : ['mean','max','count']
}))

#named aggregation (clearner output )
print(df.select_dtypes(include = 'number').groupby('a').agg(
    avg_a = ('a','mean'),
    count_a = ('a','count')
))

#transform - same number of rows as original dataframe and returns the same shape  oof series
df['dept_avg'] = df.groupby('a')['b'].transform('mean')
print(df)

#Nortmalization within group
df['z_score'] = df.groupby('a')['b'].transform(lambda x: (x-x.mean() / x.std()))
print(df)

# filter() = keep / remove groups

print(df.groupby('a').filter(lambda x: x['b'].mean()>80))

#apply() - flexible custom
def top_n(group,n=3):
    return group.nlargest(n,'dept_avg')

print(df.groupby('a').apply(top_n,n=2))

# group inspection

g = df.groupby('a')
print(g.ngroup)
print(g.groups)
# print(g.get_group('b'))
print(g.size())


# pivot tables and cross table use case - average nikalna ho sum nikalna ho ,  max/min chahiye ho , report banana ho and grouped calculations karni ho

print(pd.pivot_table(
    df,
    values='a',
    index='b',
    columns='name',
    aggfunc='mean',
    margins=True
))

# cros tabulation use when - findout the count / frequency and mostly for categorical data 
print(pd.crosstab(
    df['b'],
    df['a'],
    normalize='index'
))

# ==========================Reshaping==============================================
print(df)
df_long = df.melt(
    id_vars=['name'],
    value_vars=['name','a','b'],
    var_name='student',
    value_name='score'
)

# Pivot - long to wide
print(df_long.pivot(
    index='name',
    columns='student',
    values='score'
))
