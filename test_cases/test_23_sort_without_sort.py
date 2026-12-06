import importlib

module = importlib.import_module("23_sort_without_sort")
bubble_sort = module.bubble_sort

def test_normal_list():
    assert bubble_sort([5, 2, 9, 1]) == [1, 2, 5, 9]

def test_original_not_modified():
    original = [3, 1, 2]
    result = bubble_sort(original)
    assert result == [1, 2, 3]
    assert original == [3, 1, 2]

def test_empty_and_single():
    assert bubble_sort([]) == []
    assert bubble_sort([7]) == [7]

def test_negative_numbers():
    assert bubble_sort([-3, 4, -1, 0]) == [-3, -1, 0, 4]
