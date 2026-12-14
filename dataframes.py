# dataframes
#===========================================================
'''

import pandas as pd

data = {
    "calories":[420, 380, 390],
    "duration":[50, 40, 45]
}

df = pd.DataFrame(data)
print(df)

'''
'''
(venv) PS C:\dev\Pandas_W3> python dataframes.py
   calories  duration
0       420        50
1       380        40
2       390        45
'''
'''

# Pandas use the loc attribute to return one or more specified row(s)
# refer to the row index:
# Note: This example returns a Pandas Series.
print(df.loc[0])

'''
'''
(venv) PS C:\dev\Pandas_W3> python dataframes.py
   calories  duration
0       420        50
1       380        40
2       390        45
calories    420
duration     50
Name: 0, dtype: int64
'''
'''

# Example
# Return row 0 and 1:
# Note: When using [], the result is a Pandas DataFrame.
print(df.loc[[0,1]])

'''
#===========================================================

# Named Indexes

import pandas as pd

data = {
   "calories":[420, 380, 390],
   "duration":[50, 40, 45]
}

df = pd.DataFrame(data, index = ["day1", "day2", "day3"])
print(df)

'''
  (venv) PS C:\dev\Pandas_W3> python dataframes.py
      calories  duration
day1       420        50
day2       380        40
day3       390        45
(venv) PS C:\dev\Pandas_W3> 
'''

print(df.loc["day2"])

'''
calories    380
duration     40
Name: day2, dtype: int64
(venv) PS C:\dev\Pandas_W3> 
'''



df = pd.read_csv('data.csv')

print(df) 
print("==================================")

# Tip: use to_string() to print the entire DataFrame.
print(df.to_string())

# max_rows
print(pd.options.display.max_rows)

# In my system the number is 60, which means that if the DataFrame contains more than 60 rows, 
# the print(df) statement will return only the headers and the first and last 5 rows.
# You can change the maximum rows number with the same statement.

pd.options.display.max_rows = 9999
# pd.options.display.max_rows = 60
print("#################################################")
print(df)