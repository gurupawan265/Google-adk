def bubble_sort(arr):
    """Return a new list sorted using bubble sort.
    The function works on a copy of the input list so the original is unchanged.
    """
    n = len(arr)
    result = arr.copy()
    for i in range(n):
        # After each pass, the largest element bubbles to the end
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result

if __name__ == "__main__":
    sample = [64, 34, 25, 12, 22, 11, 90]
    print("Original:", sample)
    print("Sorted:", bubble_sort(sample))
