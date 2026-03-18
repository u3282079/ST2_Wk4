import timeit
import random


def linear_search(array, target):
    for i in range(len(array)):
        if array[i] == target:
            return i

    return -1

print("===========================")
print("Initial Test Values")
print("===========================")

test = range(1000000)
print(linear_search(test, 99999))
print(linear_search(test, -999))

print("")

print("===========================")
print("My own test Values")
print("===========================")

test = range(500)
print(linear_search(test, 499))
print(linear_search(test, -499))
