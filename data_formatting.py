# data_formatting.py

'''
import pandas as pd

df_date_fix = pd.read_csv("Bad_Data_Base_3NAs.csv")
print("----BASE-----")
print(df_date_fix.to_string())
# 22          22        45           NaN  100.0     119.0     282.0

# 25          25        60  '2020/12/25'  102.0     126.0     334.5
# 26          26        60    12/26/2020  100.0     120.0     250.0


df_date_fix['Date'] = pd.to_datetime(df_date_fix['Date'], format = 'mixed')
print("----UPDATED-----")
print(df_date_fix.to_string())
# 22          22        45    NaT         100.0     119.0     282.0

# 25          25        60    2020-12-25  102.0     126.0     334.5
# 26          26        60    12/26/2020  100.0     120.0     250.0




df_date_fix.dropna(subset=['Date'], inplace = True)
print("----NaT Removed-----")
print(df_date_fix.to_string())

# 21          21        60 2020-12-21  108.0     131.0     364.2
# 23          23        60 2020-12-23  130.0     101.0     300.0

'''


# Pandas - Fixing Wrong Data

import pandas as pd

df = pd.read_csv("Bad_Data_Base_3NAs.csv")
print("---BASELINE---")
print(df.to_string())
# 7            7       450  '2020/12/08'  104.0     134.0     253.3

# Replace a value
df.loc[7, 'Duration'] = 45

print("---Row 7 Updated---")
print(df.to_string())
# 7            7        45  '2020/12/08'  104.0     134.0     253.3


# Loop through Values
# =====================================================
df = pd.read_csv("Bad_Data_Base_3NAs.csv")
print("---BASELINE---")
print(df.to_string())

for x in df.index:
    if df.loc[x, "Duration"] > 120:
        print("x= "+ str(x))
        df.loc[x, "Duration"] = 120

print("---Row 7 Updated from 450 to 120---")
print(df.to_string())


# Removing Rows
# Another way of handling wrong data is to remove the rows that contains wrong data.
# =====================================================

df = pd.read_csv("Bad_Data_Base_3NAs.csv")
print("---BASELINE---")
print(df.to_string())

for x in df.index:
    if df.loc[x, "Duration"] > 120:
        print("x= "+ str(x))
        df.drop(x, inplace = True)

print("---Row 7 Deleted---")
print(df.to_string())

df_base = pd.read_csv("Bad_Data_Base_3NAs.csv")
print("---BASELINE AGAIN---")
print(df_base.to_string())

# Duplicates

print("---Duplicates---")
print(df_base.duplicated())

df_1 = df_base

df_1.drop_duplicates(inplace = True)
print("---dupes dropped---")
print(df_1.to_string())


# Remember: The (inplace = True) will make sure that the method does NOT return a new DataFrame, 
# but it will remove all duplicates from the original DataFrame.


'''
import pandas as pd

df = pd.read_csv('data.csv')

print(df.duplicated())
'''





