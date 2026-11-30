
import numpy as np
'''
a = np.array([1, 2, 3, 4, 5])

print(a)

'''

'''
import numpy as np

A = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(A)


print(A.ndim)
print(A.shape)
print(A.size)
print(A.dtype)
'''

'''
import numpy as np

A = np.zeros((3, 3))

print(A)

A = np.ones((2, 3))

print(A)

A = np.eye(3)

print(A)

A = np.full((2, 3), 7)

print(A)

A = np.arange(1, 10)

print(A)

'''
'''

A = np.random.rand(2, 3)

print(A)
'''

'''
import numpy as np 
A = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(A[0, 0])
print(A[1, 2])
print(A[2, 1])

print(A[0])
print(A[:, 1])

print(A[0:2, 0:2])
'''
'''
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

#C = A + B
#C = A - B
#C = A * 2
C = A/B


print(C)
'''

'''

import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

#C = A @ B



#C = np.dot(A, B)



A = np.random.randint(1, 10, (2, 3))
B = np.random.randint(1, 10, (3, 2))

C = A @ B

print(C)
print(C.shape)
'''

'''

import numpy as np

A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

B = A.T

print(B)

B = np.transpose(A)


'''
'''

import numpy as np

A = np.array([[1, 2], [3, 4]])

result = np.linalg.det(A)

print(result)
'''

'''
import numpy as np

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.linalg.inv(A)

print(B)
'''


'''
A = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(np.sum(A))
print(np.min(A))
print(np.max(A))
print(np.mean(A))
print(np.std(A))
print(np.sum(A, axis=0))
print(np.sum(A, axis=1))
'''

'''
import numpy as np

A = np.array([1, 2, 3, 4, 5, 6])

B = A.reshape(2, 3)

print(B)

B = A.reshape(3, 2)



A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

C = np.concatenate((A, B), axis=0)

print(C)

C = np.concatenate((A, B), axis=1)

print(C)

C = np.vstack((A, B))

C = np.hstack((A, B))

#Broadcasting in NumPy

import numpy as np

A = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

B = np.array([1, 2, 3])

C = A + B

print(C)
'''



# small impplementation of this numpuy

#Student marks analysis

import numpy as np

# Student marks dataset
marks = np.array([
    [80, 90, 85],
    [70, 75, 80],
    [90, 95, 92]
])

# Display matrix
print("Student Marks:")
print(marks)

# Calculate average marks
average = np.mean(marks, axis=1)

print("\nAverage Marks:")
print(average)

# Find highest marks
highest = np.max(marks, axis=1)

print("\nHighest Marks:")
print(highest)

# Find lowest marks
lowest = np.min(marks, axis=1)

print("\nLowest Marks:")
print(lowest)

# Subject-wise average
subject_avg = np.mean(marks, axis=0)

print("\nSubject Average:")
print(subject_avg)

# Transpose the dataset
print("\nTransposed Matrix:")
print(marks.T)
