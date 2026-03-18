import timeit
import random


def linear_search(array, target):
    for i in range(len(array)):
        if array[i] == target:
            return i

    return -1



# BINARY SEARCH
# An alternative to linear search is binary search. Binary search can be more efficient than
# linear search, but with a few caveats.
# First, the algorithm is more complex (this tradeoff always exists), and second,
# it requires data to be sorted. If binary search is run on unsorted data, it
# can perform just as poorly as linear search and it may produce erroneous results.

def binary_search(array, target):
    # Initialize 'pointers'
    left = 0
    right = len(array) - 1  # Account for indexing to get the right most element index
    mid = int((left + right) / 2)

    while left <= right:
        if array[mid] == target:  # If target is found
            return mid
        elif target > array[mid]:
            left = mid + 1  # We already checked the mid element, so we shift the index by 1 for the next search.
        elif target < array[mid]:
            right = mid - 1

        mid = int((left + right) / 2)  # Recalculate mid

    return -1

sorted_list = list(range(1000000))

# Test cases
target = random.randint(0, 999999)  # Random target value
linear_time = timeit.timeit(lambda: linear_search(sorted_list, target), number=100)
binary_time = timeit.timeit(lambda: binary_search(sorted_list, target), number=100)

print(f"Linear search execution time: {linear_time:.6f} seconds")
print(f"Binary search execution time: {binary_time:.6f} seconds")