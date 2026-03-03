def counting_sort(numbers):
    """Sort given numbers (integers) by counting occurrences of each number,
    then looping over counts and copying that many numbers into output list.

    Running time: O(n + k) where n is the number of items and k is the size of
    the integer range (max - min + 1), because we make one pass to count and
    one pass over the counts to rebuild the list.
    Memory usage: O(n + k) for the output (or mutated list) plus the counts
    array with one slot for each distinct integer value in the range."""

    # Handle empty or single-element lists quickly
    if len(numbers) < 2:
        return numbers

    # Find range of given numbers (minimum and maximum integer values)
    min_value = min(numbers)
    max_value = max(numbers)
    value_range = max_value - min_value + 1

    # Create list of counts with a slot for each number in input range
    counts = [0] * value_range

    # Loop over given numbers and increment each number's count
    for number in numbers:
        counts[number - min_value] += 1

    # Loop over counts and write that many numbers back into the input list
    index = 0
    for offset, count in enumerate(counts):
        value = offset + min_value
        for _ in range(count):
            numbers[index] = value
            index += 1

    # Mutate input list in place and also return it for convenience
    return numbers


def bucket_sort(numbers, num_buckets=10):
    """Sort given numbers by distributing into buckets representing subranges,
    then sorting each bucket and concatenating all buckets in sorted order.

    Running time: Typically O(n + k + sum m_i log m_i) where n is the number of
    items, k is the number of buckets, and m_i is the size of each bucket.
    With well-distributed input this is close to O(n + k); in the worst case
    when many items fall into one bucket it can degrade toward O(n^2).
    Memory usage: O(n + k) for storing all items in buckets plus the bucket
    list itself."""

    # Handle empty or single-element lists quickly
    if len(numbers) < 2:
        return numbers

    # Find range of given numbers (minimum and maximum values)
    min_value = min(numbers)
    max_value = max(numbers)
    value_range = max_value - min_value + 1

    # Create list of buckets to store numbers in subranges of input range
    # Choose bucket width so that buckets cover the whole range.
    bucket_width = max(1, (value_range + num_buckets - 1) // num_buckets)
    buckets = [[] for _ in range(num_buckets)]

    # Loop over given numbers and place each item in appropriate bucket
    for number in numbers:
        index = (number - min_value) // bucket_width
        # Clamp index to last bucket in case of rounding issues
        if index >= num_buckets:
            index = num_buckets - 1
        buckets[index].append(number)

    # Sort each bucket using Python's built-in sort (could be any algorithm)
    for bucket in buckets:
        bucket.sort()

    # Loop over buckets and write numbers back into the original list
    write_index = 0
    for bucket in buckets:
        for value in bucket:
            numbers[write_index] = value
            write_index += 1

    # Mutate input list in place and also return it for convenience
    return numbers