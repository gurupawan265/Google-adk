"""
binary_search.py – binary search on a sorted list.

Returns the index of the target value, or -1 if not present.
The original list is never modified.
"""


def binary_search(arr, target):
    """
    Perform binary search on a sorted list `arr`.

    Parameters
    ----------
    arr : list
        A list sorted in ascending order.
    target : Any
        The value to locate.

    Returns
    -------
    int
        Index of `target` in `arr`, or -1 if not found.
    """
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9, 11, 13]
    test_keys = [7, 2, 13, 0]
    for key in test_keys:
        idx = binary_search(data, key)
        print(f"binary_search({key}) → {idx}")