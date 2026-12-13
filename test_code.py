from main import bubble_sort, sum_of_squares


def test_bubble_sort_sorts_numbers():
    values = [64, 34, 25, 12, 22, 11, 90]

    assert bubble_sort(values) == [11, 12, 22, 25, 34, 64, 90]


def test_bubble_sort_handles_empty_list():
    assert bubble_sort([]) == []


def test_bubble_sort_handles_already_sorted_list():
    values = [1, 2, 3, 4]

    assert bubble_sort(values) == values


def test_sum_of_squares_sums_each_square():
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_of_squares_handles_empty_iterable():
    assert sum_of_squares([]) == 0