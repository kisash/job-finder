import pandas as pd

df = pd.read_csv('postings.csv')
print(df.shape)
print(df.columns.tolist())
print(df["normalized_salary"].describe())
pd.set_option('display.max_columns', None)


print(df["normalized_salary"].notna().mean())
with_salary = df[df['normalized_salary'].notna()]
print(with_salary[[
    'title','min_salary','max_salary','pay_period','normalized_salary']].head(10))
print(df['pay_period'].value_counts())
print(df['normalized_salary'].sort_values(ascending=False).head(10))
print(df.loc[9237,['title','min_salary','max_salary','pay_period']])