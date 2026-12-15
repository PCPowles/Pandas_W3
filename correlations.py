# correlations.py
# https://www.w3schools.com/python/pandas/pandas_correlations.asp
'''
Result Explained
The Result of the corr() method is a table with a lot of numbers that 
represents how well the relationship is between two columns.

The number varies from -1 to 1.

1 means that there is a 1 to 1 relationship (a perfect correlation), 
and for this data set, each time a value went up in the first column, 
the other one went up as well.

What is a good correlation? It depends on the use, 
but I think it is safe to say you have to have at 
least 0.6 (or -0.6) to call it a good correlation.

'''

import pandas as pd

df = pd.read_csv("data.csv")
df_corr_calc = df.corr()

print(df_corr_calc)

'''
(venv) PS C:\dev\Pandas_W3> python correlations.py
          Duration     Pulse  Maxpulse  Calories
Duration  1.000000 -0.155408  0.009403  0.922717
Pulse    -0.155408  1.000000  0.786535  0.025121
Maxpulse  0.009403  0.786535  1.000000  0.203813
Calories  0.922717  0.025121  0.203813  1.000000
'''