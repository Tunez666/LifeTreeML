import numpy as np
import pandas as pd

scal = np.array(5)
vector = np.array([1, 2, 3, 4, 5])
matrix = np.array([
    [2, 3, 5, 9],
    [1, 5, 6, 0],
    [3, 6, 7, 3]
])

print("инфа про скаляр")
print( scal.shape )
print( scal.ndim )
print( scal.size )
print( scal.dtype )

print("инфа про вектор")
print( vector.shape )
print( vector.ndim )
print( vector.size )
print( vector.dtype )

print("инфа про матрицу")
print( matrix.shape )
print( matrix.ndim )
print( matrix.size )
print( matrix.dtype )

print("Вычтсления:")
print("матрица:")
print(matrix * 3)
print("вектор:")
print(vector + 10)
