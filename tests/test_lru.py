import pytest

from paging.lru import lru


def test_lru_counts_page_faults():
    assert lru([1, 2, 3, 1, 4, 1], frames=3) == 4


def test_lru_refreshes_page_on_reuse():
    assert lru([2, 5, 7, 5, 1, 2, 7], frames=3) == 6


def test_lru_has_no_belady_anomaly():
    pages = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    assert lru(pages, frames=3) == 10
    assert lru(pages, frames=4) == 8


def test_lru_rejects_zero_frames():
    with pytest.raises(ValueError):
        lru([1], frames=0)


def test_lru_reuse_keeps_other_pages():
    assert lru([1, 2, 3, 2, 1], frames=3) == 3
