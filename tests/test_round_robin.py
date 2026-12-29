import pytest

from scheduling.fcfs import fcfs
from scheduling.round_robin import round_robin
from scheduling.task import Slice, Task


def test_round_robin_puts_new_tasks_before_preempted():
    tasks = [
        Task(id=1, arrival_time=0, burst_time=5),
        Task(id=2, arrival_time=1, burst_time=3),
        Task(id=3, arrival_time=2, burst_time=1),
    ]
    expected = [
        Slice(1, 0, 2),
        Slice(2, 2, 4),
        Slice(3, 4, 5),
        Slice(1, 5, 7),
        Slice(2, 7, 8),
        Slice(1, 8, 9),
    ]
    assert round_robin(tasks, quantum=2) == expected


def test_round_robin_rejects_zero_quantum():
    with pytest.raises(ValueError):
        round_robin([], quantum=0)


def test_round_robin_waits_for_next_arrival():
    tasks = [
        Task(id=1, arrival_time=0, burst_time=2),
        Task(id=2, arrival_time=5, burst_time=1),
    ]
    expected = [
        Slice(1, 0, 2),
        Slice(2, 5, 6),
    ]
    assert round_robin(tasks, quantum=2) == expected


def test_round_robin_with_large_quantum_matches_fcfs():
    tasks = [
        Task(id=1, arrival_time=0, burst_time=5),
        Task(id=2, arrival_time=1, burst_time=3),
        Task(id=3, arrival_time=2, burst_time=1),
    ]
    assert round_robin(tasks, quantum=10) == fcfs(tasks)
