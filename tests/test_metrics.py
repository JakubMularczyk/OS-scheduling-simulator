import pytest

from scheduling.task import Task, Slice
from scheduling.metrics import compute_metrics, Metrics


def test_empty_list():
    with pytest.raises(ValueError):
        compute_metrics([], [])


def test_fcfs_with_break():
    tasks = [
        Task(id=1, arrival_time=0, burst_time=3),
        Task(id=2, arrival_time=1, burst_time=2),
        Task(id=3, arrival_time=7, burst_time=1),
    ]
    expected = [
        Slice(task_id=1, start_time=0, end_time=3),
        Slice(task_id=2, start_time=3, end_time=5),
        Slice(task_id=3, start_time=7, end_time=8),
    ]

    expected_metrics = Metrics(
        avg_waiting_time=pytest.approx(2 / 3), avg_turnaround_time=pytest.approx(8 / 3)
    )
    assert compute_metrics(tasks, expected) == expected_metrics


def test_na_raty():
    tasks = [
        Task(id=1, arrival_time=0, burst_time=4),
        Task(id=2, arrival_time=0, burst_time=2),
    ]
    slices = [
        Slice(task_id=1, start_time=0, end_time=2),
        Slice(task_id=2, start_time=2, end_time=4),
        Slice(task_id=1, start_time=4, end_time=6),
    ]
    expected = Metrics(avg_waiting_time=2, avg_turnaround_time=5)
    assert compute_metrics(tasks, slices) == expected
