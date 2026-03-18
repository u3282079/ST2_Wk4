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
print("=====================")
print("Initial Example")
print("=====================")

unsorted_list = [64, 1, 12, 22, 11]
sorted_list = insertion_sort(unsorted_list)
print("Sorted array:", sorted_list)

print("")

print("=====================")
print("My test")
print("=====================")

unsorted_list = [99, 95, 1]
sorted_list = insertion_sort(unsorted_list)
print("Sorted array:", sorted_list)