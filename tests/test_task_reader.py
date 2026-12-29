from scheduling.task import Task
from scheduling.task_reader import read_tasks


def test_read_tasks(tmp_path):
    path = tmp_path / "tasks.csv"
    path.write_text("id,arrival_time,burst_time\n1,0,3\n2,1,2\n")

    expected = [
        Task(1, 0, 3),
        Task(2, 1, 2),
    ]
    assert read_tasks(path) == expected
