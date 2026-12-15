# Вариант 1
import numpy as np

def number_is_simple(m):
    devisor_counter = 0
    for i in range(1,m+1):
        if m % i == 0:
            devisor_counter = devisor_counter + 1
    if devisor_counter == 2:
        log = True
    else:
        log = False
    return log

def number_of_primes(n):
    k = 0
    for i in range(1,n):
        if number_is_simple(i):
            k = k + 1
    return k

print("Input: n = ")
n = int(input())
print("Output:")
print(number_of_primes(n))