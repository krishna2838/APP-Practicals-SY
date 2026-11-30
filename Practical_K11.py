# Experiment 11: Pandas Series with 10 random numbers

import pandas as pd
import numpy as np

data = np.random.randint(1, 100, 10)
series = pd.Series(data)

print("Pandas Series:")
print(series)

print("First Element:", series[0])

print("Filtered Values greater than 50:")
print(series[series > 50])

print("Mean:", series.mean())
print("Median:", series.median())
print("Minimum:", series.min())
print("Maximum:", series.max())
