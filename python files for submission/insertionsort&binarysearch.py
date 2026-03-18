import random
import timeit

def insertion_sort(arr):
    """
    Insertion Sort: A simple sorting algorithm that builds the final sorted
    array one item at a time. It takes each element from the input list and
    inserts it into its correct position in the sorted part of the array.

    Args:
    arr (list): The input list to be sorted.

    Returns:
    list: The sorted list in ascending order.
    """

    # Traverse through all elements in the list, starting from the second element (index 1)
    for i in range(1, len(arr)):

        # Store the current element to be compared and inserted into the sorted part of the list
        current_element = arr[i]

        # Move elements of the sorted part of the list that are greater than the current element
        # to one position ahead of their current position
        j = i - 1
        while j >= 0 and current_element < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1

        # Insert the current element into its correct position in the sorted part of the list
        arr[j + 1] = current_element

    return arr

# Example usage:
# unsorted_list = [95, 99, 1, 25, 31, 27]
# unsorted_list = [2013, 2016, 2019, 2022, 2024, 2014, 1986, 1983, 1988, 1985]
unsorted_list = [4013, 5023, 7016, 8017, 3018, 4019, 5020, 3921, 2527, 2750, 2590, 2323, 2795, 2617, 2612, 2602, 2912]

sorted_list = insertion_sort(unsorted_list)
print("Sorted array:", sorted_list)


# BINARY SEARCH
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

insertion_sort_time = timeit.timeit(lambda: insertion_sort(unsorted_list.copy()), number=1)
print(f"Insertion Sort Execution Time: {insertion_sort_time:.6f} seconds")
linear_time = timeit.timeit(lambda: binary_search(unsorted_list, target), number=1)
print(f"Binary Search Execution Time: {linear_time:.6f} seconds")
