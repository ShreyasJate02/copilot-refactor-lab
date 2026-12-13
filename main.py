def bubble_sort(values):
    """Sort values in ascending order in place using bubble sort."""
    # This bubble_sort function has been refactored.
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True
        if not swapped:
            break
    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the given numbers."""
    # This sum_of_squares function has been simplified.
    return sum(number ** 2 for number in numbers)