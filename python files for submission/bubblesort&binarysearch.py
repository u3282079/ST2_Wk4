import random
import timeit

# BUBBLE SORT
def bubble_sort(arr):
    """
    Bubble Sort: A simple sorting algorithm that repeatedly steps through the list,
    compares adjacent elements, and swaps them if they are in the wrong order.

    Args:
    arr (list): The input list to be sorted.

    Returns:
    list: The sorted list in ascending order.
    """

    # Get the length of the input list
    n = len(arr)

    # Traverse through all elements in the list
    for i in range(n):

        # Flag to optimize the algorithm
        # If no swaps are performed in an iteration, the list is already sorted, and we can stop early
        swapped = False

        # Last i elements are already in place, so we don't need to compare them again
        for j in range(0, n - i - 1):

            # Compare adjacent elements
            if arr[j] > arr[j + 1]:

                # Swap if the element found is greater than the next element
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

                # Set the swapped flag to True to indicate that a swap occurred in this iteration
                swapped = True

        # If no two elements were swapped in the inner loop, the list is sorted, and we can exit early
        if not swapped:
            break

    return arr

# Example usage:
# unsorted_list = [95, 99, 1, 25, 31, 27]
# unsorted_list = [2013, 2016, 2019, 2022, 2024, 2014, 1986, 1983, 1988, 1985]
unsorted_list = [4013, 5023, 7016, 8017, 3018, 4019, 5020, 3921, 2527, 2750, 2590, 2323, 2795, 2617, 2612, 2602, 2912]

sorted_list = bubble_sort(unsorted_list)
print("Sorted array:", sorted_list)


def binary_search(array, target):

    # Initialize 'pointers'
    left = 0
    right = len(array) - 1 # Account for indexing to get the right most element index
    mid = int((left + right)/2)

    while left <= right:
        if array[mid] == target: # If target is found
            return mid
        elif target > array[mid]:
            left = mid + 1 # We already checked the mid element, so we shift the index by 1 for the next search.
        elif target < array[mid]:
            right = mid - 1

        mid = int((left + right)/2) # Recalculate mid

    return -1

test = range(len(sorted_list))
print("Array Length: ", len(sorted_list))
print(binary_search(test, 3))
print(binary_search(test, 15))

unsorted_list = [random.randint(1, 1000) for n in range(10000)]
target = random.randint(1, 1000)

bubble_sort_time = timeit.timeit(lambda: bubble_sort(unsorted_list.copy()), number=1)
print(f"Bubble Sort Execution Time: {bubble_sort_time:.6f} seconds")
binary_time = timeit.timeit(lambda: binary_search(unsorted_list, target), number=1)
print(f"Binary Search Execution Time: {binary_time:.6f} seconds")
