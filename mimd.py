# MIMD - Multiple Instruction Multiple Data 

from multiprocessing import Process, Queue

def compute_row(A, B, row_index, q):
    n = len(A)
    row_result = []

    for j in range(n):
        total = 0
        for k in range(n):
            total += A[row_index][k] * B[k][j]
        row_result.append(total)

    q.put((row_index, row_result))


if __name__ == "__main__":

    A = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    B = [
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1]
    ]

    n = len(A)
    q = Queue()
    processes = []

    for i in range(n):
        p = Process(target=compute_row, args=(A, B, i, q))
        processes.append(p)
        p.start()

    result = [None] * n

    for _ in range(n):
        row_index, row_value = q.get()
        result[row_index] = row_value

    for p in processes:
        p.join()

    print("\nMIMD Result:")
    for row in result:
        print(row)