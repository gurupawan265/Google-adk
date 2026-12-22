"""
insertion_sort.py – insertion sort implementation.

Returns a new sorted list without modifying the original input.
"""


def insertion_sort(arr):
    """
    Sort a list using insertion sort.

    Parameters
    ----------
    arr : list
        The list to sort.

    Returns
    -------
    list
        A new list containing the same elements in sorted order.
    """
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


if __name__ == "__main__":
    sample = [64, 34, 25, 12, 22, 11, 90]
    print("Original:", sample)
    print("Sorted:  ", insertion_sort(sample))