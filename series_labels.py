# series_labels

import pandas as pd

a = [1, 7, 2]

myvar = pd.Series(a)
print(myvar)

# Labeled by Index Number
print(myvar[0])

'''
# series_labels

import pandas as pd

a = [1, 7, 2]

myvar = pd.Series(a)

print(myvar)

# Labeled by Index Number
print(myvar[0])

'''


# Create your own labels

a = [1, 7, 2]
myvar =""
myvar = pd.Series(a, index = ['x','y','z'])

print(myvar)
print(myvar['y'])

'''
x    1
y    7
z    2
dtype: int64
7
'''

# Key/Value Objects as Series
# You can also use a key/value object, like a dictionary, when creating a Series.
# Note: The keys of the dictionary become the labels.

calories = {"day1":420, "day2":380, "day3":390}

myvar = pd.Series(calories)
print(myvar)

'''
day1    420
day2    380
day3    390
'''

# To select only some of the items in the dictionary, 
# use the index argument and specify only the items you want to include in the Series.
# Example
# Create a Series using only data from "day1" and "day2":

myvar = pd.Series(calories, index = ["day1","day2"])
print (myvar)

'''
day1    420
day2    380
dtype: int64
'''


