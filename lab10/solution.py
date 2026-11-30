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

def transpose_matrix(matrix):
    arr = np.asarray(matrix)
    return arr.T.tolist()

def solve_system(matrix, vector):
    arr = np.asarray(matrix)
    vec = np.asarray(vector)
    x = np.linalg.solve(arr, vec)
    x = np.round(x, 6)
    return x.tolist()

def tensor_channel_mean(tensor):
    arr = np.asarray(tensor).mean(axis=-1)
    return arr.tolist()

def point_distance(first, second):
    arr1 = np.asarray(first)
    arr2 = np.asarray(second)
    evcl = np.linalg.norm(arr1 - arr2)
    return round(float(evcl), 6)










    
