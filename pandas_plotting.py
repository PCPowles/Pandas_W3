# pandas_plotting.py

import pandas as pd
import matplotlib
import matplotlib.pyplot as plt


print(matplotlib.__version__)

df = pd.read_csv("data.csv")
print(df.to_string())

'''
# All Line data
df.plot()
plt.show()
'''

# Scatter Plot
# A scatter plot needs an x- and a y-axis.
'''
# Good Correlation
df.plot(kind = 'scatter', x = 'Duration', y = 'Calories')
plt.show()
'''


# Scatter Plot 2
'''
# Bad Correlation / Not Correlated
df.plot(kind = 'scatter', x = 'Duration', y = 'Maxpulse')
plt.show()
'''

# Bar Chart
'''
df["Duration", "Calories"].plot(kind = 'hist')
plt.show()
'''


# 2 bar Chart
plt.hist(df['Duration'], color='blue')
plt.hist(df['Maxpulse'], color='green')

plt.show()




