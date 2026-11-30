import numpy as np

def make_table(rows, columns):
    arr = np.arange(rows * columns).reshape(rows, columns)
    return arr.tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    arr = np.asarray(matrix)
    arr_rec = arr[row_start:row_stop, column_start:column_stop]
    return arr_rec.tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
        arr = np.asarray(matrix).copy()
        arr[row_start:row_stop, column_start:column_stop] = value
        return arr.tolist()

def matrix_vector_product(matrix, vector):
    arr = np.asarray(matrix)
    vec = np.asarray(vector)
    arr_vec = arr @ vec
    return arr_vec.tolist()

def matrix_multiply(left, right):
    arr1 = np.asarray(left)
    arr2 = np.asarray(right)
    return (arr1 @ arr2).tolist()
