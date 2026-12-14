def bubble_sort(numbers):
    """Sort a list in ascending order in place.

    Args:
        numbers: A list of comparable numbers.

    Returns:
        The sorted list.
    """
    for i in range(len(numbers) - 1):
        swapped = False
        for j in range(len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True
        if not swapped:
            break
    return numbers


def sum_of_squares(numbers):
    """Return the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)
