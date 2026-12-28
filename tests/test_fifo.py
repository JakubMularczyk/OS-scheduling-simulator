import pytest

from paging.fifo import fifo


def test_fifo_counts_page_faults():
    assert fifo([1, 2, 3, 1, 4, 1], frames=3) == 5


def test_fifo_rejects_zero_frames():
    with pytest.raises(ValueError):
        fifo([1], frames=0)


def test_fifo_shows_belady_anomaly():
    pages = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    assert fifo(pages, frames=3) == 9
    assert fifo(pages, frames=4) == 10


def test_fifo_ignores_reuse_when_evicting():
    assert fifo([2, 5, 7, 5, 1, 2, 7], frames=3) == 5
