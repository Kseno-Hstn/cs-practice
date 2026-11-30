import numpy as np

def make_hours():
    arr = np.arange(0, 22, 3)
    return arr.tolist()

def vector_report(values):
    arr = np.asarray(values, dtype=float)
    return {'третий': float(arr[2]), 'последний': float(arr[-1]),
            'срез': arr[2:6].tolist(), 'каждый второй': arr[::2].tolist(),
            'развёрнутый вектор': arr[::-1].tolist()}
print(vector_report(make_hours()))
    
