from scheduling.task import Task, Slice
from scheduling.fcfs import fcfs

def test_fcfs_waits_for_late_task():
    tasks = [Task(1, 0, 3), Task(2, 1, 2), Task(3, 7, 1)]
    expected = [
                Slice(task_id=1, start_time=0, end_time=3),
                Slice(task_id=2, start_time=3, end_time=5),
                Slice(task_id=3, start_time=7, end_time=8)
                ]
    result = fcfs(tasks)
    assert result == expected
def test_fcfs_mixed_tasks():
    tasks = [Task(1, 0, 3), Task(3, 7, 1),Task(2, 1, 2)]
    expected = [
                Slice(task_id=1, start_time=0, end_time=3),
                Slice(task_id=2, start_time=3, end_time=5),
                Slice(task_id=3, start_time=7, end_time=8)
                ]
    result = fcfs(tasks)
    assert result == expected
