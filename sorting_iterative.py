def is_sorted(items):
    """Return True if the given list is sorted in non-decreasing order."""
    for index in range(1, len(items)):
        if items[index - 1] > items[index]:
            return False
    return True


def bubble_sort(items):
    """Sort the list in place using bubble sort."""
    n = len(items)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:
            break


def selection_sort(items):
    """Sort the list in place using selection sort."""
    n = len(items)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if items[j] < items[min_index]:
                min_index = j
        if min_index != i:
            items[i], items[min_index] = items[min_index], items[i]


def insertion_sort(items):
    """Sort the list in place using insertion sort."""
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current

