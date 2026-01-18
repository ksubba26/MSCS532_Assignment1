def insertion_sort_descending(A):
    """
    Sorts the list A in monotonically decreasing order
    using the Insertion Sort algorithm.
    """
    n = len(A)

    for i in range(1, n):
        key = A[i]
        j = i - 1

        #Move elements that are smaller than key
        #one position to the right
        while j >= 0 and A[j] < key:
            A[j + 1] = A[j]
            j -= 1

        A[j + 1] = key
#usage
if __name__ == "__main__":
    arr = [5, 2, 4, 6, 1, 3]
    print("Original array:", arr)

    insertion_sort_descending(arr)

    print("Sorted array (descending):", arr)