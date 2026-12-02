import random

from exercises.ex01_search_range.search import _lower_bound, _upper_bound, search_range


def test_lower_bound_returns_len_when_all_smaller():
    assert _lower_bound([1, 2, 3], 4) == 3
    assert _lower_bound([], 1) == 0


def test_lower_bound_finds_first_equal():
    assert _lower_bound([1, 2, 2, 2, 3], 2) == 1


def test_upper_bound_skips_equal_elements():
    assert _upper_bound([1, 2, 2, 2, 3], 2) == 4
    assert _upper_bound([2, 2, 2], 2) == 3  # ไม่มีตัวที่ > target ต้องคืน len


def test_found_with_duplicates():
    assert search_range([5, 7, 7, 8, 8, 10], 8) == (3, 4)


def test_found_single_occurrence():
    assert search_range([1, 3, 5, 9], 5) == (2, 2)


def test_not_found_in_middle():
    assert search_range([5, 7, 7, 8, 8, 10], 6) == (-1, -1)


def test_target_larger_than_all():
    assert search_range([1, 2, 3], 4) == (-1, -1)


def test_target_smaller_than_all():
    assert search_range([1, 2, 3], 0) == (-1, -1)


def test_empty_list():
    assert search_range([], 1) == (-1, -1)


def test_all_elements_equal():
    assert search_range([2, 2, 2, 2], 2) == (0, 3)


def test_target_at_both_ends():
    nums = [1, 1, 4, 6, 9, 9, 9]
    assert search_range(nums, 1) == (0, 1)
    assert search_range(nums, 9) == (4, 6)


def test_large_input():
    nums = [i // 3 for i in range(300_000)]  # ทุกค่าซ้ำกัน 3 ครั้ง
    assert search_range(nums, 12_345) == (37_035, 37_037)


def test_single_element_found():
    assert search_range([7], 7) == (0, 0)


def test_single_element_not_found():
    assert search_range([7], 3) == (-1, -1)
    assert search_range([7], 9) == (-1, -1)


def test_negative_numbers():
    assert search_range([-5, -3, -3, 0, 2], -3) == (1, 2)
    assert search_range([-5, -3, -3, 0, 2], -4) == (-1, -1)


def _brute(nums, target):
    """ตัวเฉลยแบบวนหาทีละตัว (O(n)) ใช้ใน test เท่านั้น"""
    idx = [i for i, x in enumerate(nums) if x == target]
    return (idx[0], idx[-1]) if idx else (-1, -1)


def test_matches_brute_force():
    rng = random.Random(0)  # fix seed ให้ผลซ้ำได้
    for _ in range(500):
        nums = sorted(rng.randint(-5, 5) for _ in range(rng.randint(0, 12)))
        target = rng.randint(-7, 7)
        assert search_range(nums, target) == _brute(nums, target), (nums, target)
