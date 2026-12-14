# pandas_intro.py
# https://github.com/pandas-dev/pandas

import pandas as pd

mydataset = {
    'cars':['BMW','Volvo','Ford'],
    'passings':[3, 7, 2]
}

myvar = pd.DataFrame(mydataset)

print(myvar)
print(f"Pandas Version: " + str(pd.__version__))


'''
(venv) PS C:\dev\Pandas_W3> python pandas_intro.py
    cars  passings
0    BMW         3
1  Volvo         7
2   Ford         2
'''