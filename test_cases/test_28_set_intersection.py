import importlib

module = importlib.import_module("28_set_intersection")
set_intersection = module.set_intersection

def test_normal_sets():
    assert set_intersection({1, 2, 3}, {2, 3, 4}) == {2, 3}

def test_empty_set():
    assert set_intersection(set(), {1, 2, 3}) == set()

def test_no_common_elements():
    assert set_intersection({1, 2}, {3, 4}) == set()

def test_negative_and_identical_elements():
    assert set_intersection({-1, -2, 0}, {-2, 0, 5}) == {-2, 0}
