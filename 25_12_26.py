
#covariance calculation using numpy
import numpy as np 

study_hours = [1,2,3,4]
marks = [2,4,6,8]

result = np.cov(study_hours , marks)

print(result)

#covariance calculation of single place

covariance = np.cov(study_hours, marks)[1, 0]

print(covariance)

#correlation calculation 
import numpy as np
result2 = np.corrcoef(study_hours, marks)
print(result2)

#correlation matrix
import pandas as pd

data = {
    "Study_Hours": [1, 2, 3, 4, 5],
    "Sleep_Hours": [8, 7, 6, 7, 8],
    "Attendance": [50, 60, 70, 80, 90],
    "Marks": [30, 40, 55, 70, 90]
}

df = pd.DataFrame(data)

correlation_matrix = df.corr(
    method="pearson"
)

print(correlation_matrix)