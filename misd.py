# MISD - Multiple Instruction Single Data

import threading
import numpy as np

lock = threading.Lock()

A = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

B = np.array([
    [9, 8, 7],
    [6, 5, 4],
    [3, 2, 1]
])

def numpy_method():
    result = np.dot(A, B)
    with lock:
        print("\nMISD - NumPy Result:")
        print(result)

def manual_method():
    n = len(A)
    result = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                result[i][j] += A[i][k] * B[k][j]
    with lock:
        print("\nMISD - Manual Result:")
        for row in result:
            print(row)

t1 = threading.Thread(target=numpy_method)
t2 = threading.Thread(target=manual_method)

t1.start()
t2.start()

t1.join()
t2.join()