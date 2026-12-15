# Вариант 1
import numpy as np

def get_min_and_its_index(A, l):
    min_val = A[0]
    min_ind = 0
    for i in range(1,l):
        val_cur = A[i]
        if val_cur<min_val:
            min_val = val_cur
            min_ind = i
    return [min_val, min_ind]

def get_max_and_its_index(A, l):
    max_val = A[0]
    max_ind = 0
    for i in range(1,l):
        val_cur = A[i]
        if val_cur>max_val:
            max_val = val_cur
            max_ind = i
    return [max_val, max_ind]

def find_saddle_point(A, n, m):
    list_of_max = [0 for i in range(n)]
    list_of_max_indices = [0 for i in range(n)]
    for i in range(n):
        [list_of_max[i], list_of_max_indices[i]] = get_max_and_its_index(A[i,:], m)
    i = get_min_and_its_index(list_of_max, n)[1]
    j = list_of_max_indices[i]
    i_new = get_min_and_its_index(A[:,j], n)[1]
    if i_new == i:
        string = "(" + str(i) + ", " + str(j) + ")"
    else:
        string = "None"
    return string
        
print("n = ")
n = int(input())
print("m = ")
m = int(input())
A = np.array([[0 for i in range(m)] for j in range(n)])
for i in range(n):
    for j in range(m):
        print("A[" + str(i) + ", " + str(j) + "] =")
        A[i][j] = int(input())
print("Input: A = ")        
print(A)
print("Output: "+find_saddle_point(A, n, m))