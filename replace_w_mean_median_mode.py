# replace_w_mean_median_mode.py
# https://www.w3schools.com/python/pandas/pandas_cleaning_empty_cells.asp
import pandas as pd

# MEAN
#==================================================================
df = pd.read_csv("Bad_Data_Base_3NAs.csv")
# df_no_blanks = df.fillna(0)
df_no_blanks = df
print(df_no_blanks.to_string())
print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")

x = df_no_blanks["Calories"].mean()
print("Mean filled with Zeros: " + str(x))
print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")

df_w_mean = df.fillna({"Calories": x}, inplace = False)
print("Calories filled with Mean: " + df_w_mean.to_string())
print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")

print("New Mean: " + str(df_w_mean["Calories"].mean()))
# 18          18        45  '2020/12/18'   90.0     112.0    304.68


# MEDIAN
#==================================================================
df = pd.read_csv("Bad_Data_Base_3NAs.csv")
print("Baseline df: " + df.to_string())

x = df["Calories"].median()
print("Calories Median w Blanks: " + str(x))


df_w_median = df.fillna({"Calories": x}, inplace = False)
print("df_w_median: " + df_w_median.to_string())

# 18          18        45  '2020/12/18'   90.0     112.0     291.2




# MODE
#==================================================================
df = pd.read_csv("Bad_Data_Base_3NAs.csv")

x = df["Calories"].mode()[0]
print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
print("Mode: " + str(x))

df_w_mode = df.fillna({"Calories":x}, inplace = False)
print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
print(df_w_mode.to_string())


# 18          18        45  '2020/12/18'   90.0     112.0     300.0








