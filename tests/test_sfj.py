from scheduling.sjf import sjf
from scheduling.task import Task, Slice

def test_sjf_runs_shortest_path():
    tasks = [
        Task(id=1, arrival_time=0, burst_time=5),
        Task(id=2, arrival_time=1, burst_time=3),
        Task(id=3, arrival_time=2, burst_time=1),
    ]
    expected = [
        Slice(1, 0, 5),
        Slice(3, 5, 6),
        Slice(2, 6, 9),
    ]
    assert sjf(tasks) == expected

def test_sjf_ties_by_id():
    tasks = [
        Task(id=2, arrival_time=0, burst_time=3),
        Task(id=1, arrival_time=0, burst_time=3),
    ]
    expected = [
        Slice(1, 0, 3),
        Slice(2,3,6)
    ]
    assert sjf(tasks) == expected
def test_sjf_waits_for_next_arrival():
    tasks = [
        Task(id=1, arrival_time=0, burst_time=2),
        Task(id=2, arrival_time=5, burst_time=1),
        Task(id=3, arrival_time=2, burst_time=1),
    ]
    expected = [
        Slice(1, 0, 2),
        Slice(3, 2, 3),
        Slice(2, 5, 6),
    ]
    assert sjf(tasks) == expected