#mean without numpy

dataset = [1, 2, 3, 4, 5]

total = sum(dataset)
N = len(dataset)
mean = total / N if N > 0 else 0

print("Mean:", mean)


#using numpy
import numpy as np

dataset2 = np.array([1, 2, 3, 4, 5])
mean2 = np.mean(dataset2)
print("Mean using numpy:", mean2)


#variance without numpy
import numpy as np
dataset3 = [10, 20, 30, 40, 50]
mean = sum(dataset3) / len(dataset3)
variance = sum((x - mean) ** 2 for x in dataset3) / len(dataset3)
print("Variance:", variance)

#variance using numpy
dataset4 = np.array([10, 20, 30, 40, 50])
variance2 = np.var(dataset4)
print("Variance using numpy:", variance2)   

#sample variance using numpy
dataset5 = np.array([10, 20, 30, 40, 50])
sample_variance = np.var(dataset5, ddof=1)
print("Sample Variance using numpy:", sample_variance)

#standard deviation with numpy
dataset6 = np.array([10, 20, 30, 40, 50])
std_dev = np.std(dataset6)
print("Standard Deviation using numpy:", std_dev)

#standard deviation without numpy
dataset7 = [10, 20, 30, 40, 50]
mean = sum(dataset7) / len(dataset7)
variance = sum((x - mean) ** 2 for x in dataset7) / len(dataset7)
std_dev2 = variance ** 0.5
print("Standard Deviation without numpy:", std_dev2)

#sample standard deviation using numpy
dataset8 = np.array([10, 20, 30, 40, 50])
sample_std_dev = np.std(dataset8, ddof=1)
print("Sample Standard Deviation using numpy:", sample_std_dev)

from sklearn.preprocessing import StandardScaler
import numpy as np

data = np.array([
    [10],
    [20],
    [30],
    [40],
    [50]
])

scaler = StandardScaler()

scaled_data = scaler.fit_transform(data)

print("sklearn:", scaled_data)


import numpy as np
from scipy.stats import skew

data = np.array([20, 22, 25, 28, 150])

result = skew(data)

print("Skewness:", result)

#example of negative skewness

data = np.array([10, 85, 88, 90, 92])

result = skew(data)

print("Skewness-ve:", result)

#log transformation
import numpy as np

prices = np.array([20, 25, 30, 35, 500])

log_prices = np.log1p(prices)

print("Log Transformed Prices:", log_prices)


#real world implentation 
import pandas as pd

data = pd.DataFrame({
    "Age": [20, 22, 25, 30, 35],
    "Salary": [20000, 25000, 30000, 40000, 150000],
    "Marks": [60, 70, 75, 80, 90]
})

print("Mean:")
print(data.mean())

print("\nVariance:")
print(data.var())

print("\nStandard Deviation:")
print(data.std())

print("\nSkewness:")
print(data.skew())

