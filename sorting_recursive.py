def merge_sort(items):
    """Sort the list in place using merge sort."""
    if len(items) <= 1:
        return

    mid = len(items) // 2
    left = items[:mid]
    right = items[mid:]

    merge_sort(left)
    merge_sort(right)

    i = j = k = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            items[k] = left[i]
            i += 1
        else:
            items[k] = right[j]
            j += 1
        k += 1

    while i < len(left):
        items[k] = left[i]
        i += 1
        k += 1

    while j < len(right):
        items[k] = right[j]
        j += 1
        k += 1


def quick_sort(items):
    """Sort the list in place using quick sort."""

    def _quick_sort(lo, hi):
        if lo >= hi:
            return
        pivot_index = partition(lo, hi)
        _quick_sort(lo, pivot_index - 1)
        _quick_sort(pivot_index + 1, hi)

    def partition(lo, hi):
        pivot = items[hi]
        i = lo
        for j in range(lo, hi):
            if items[j] <= pivot:
                items[i], items[j] = items[j], items[i]
                i += 1
        items[i], items[hi] = items[hi], items[i]
        return i

    _quick_sort(0, len(items) - 1)

