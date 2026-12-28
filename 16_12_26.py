#matrix
#add

#matrix operations
import numpy as np
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
addd = a + b
sub = a - b
mul = a * b
print(addd)
print(sub)
print(mul)
print(a)
print(type(a))
print(a.shape)


#tensor
import numpy as np
tensor = np.random.rand(3,4,6)
print(tensor)
print(type(tensor))
print(tensor.shape) 

#matrix multiplication
import numpy as np
c = np.dot(a, b)
print(c)
d = (a @ b)
print("Matrix multiplication using @ operator:", d)

#transpose of a matrix
print("Transpose of matrix a:")
print(a.T)

#identity matrix
identity_matrix = np.eye(3)
print("Identity Matrix:")
print(identity_matrix)

#determinant of a matrix
determinat = np.linalg.det(a)
print("Determinant of matrix a:", determinat)   