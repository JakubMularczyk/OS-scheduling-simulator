from dataclasses import dataclass

from scheduling.task import Slice, Task


@dataclass(frozen=True)
class Metrics:
    avg_waiting_time: float
    avg_turnaround_time: float


def compute_metrics(tasks: list[Task], slices: list[Slice]) -> Metrics:

    if not tasks:
        raise ValueError("No tasks")

    end_times = {}
    for time_slice in slices:
        end_times[time_slice.task_id] = time_slice.end_time
    total_waiting_time = 0
    total_turnaround_time = 0
    for task in tasks:
        turnaound = end_times[task.id] - task.arrival_time
        total_turnaround_time += turnaound
        total_waiting_time += turnaound - task.burst_time
    return Metrics(
        avg_waiting_time=total_waiting_time / len(tasks),
        avg_turnaround_time=total_turnaround_time / len(tasks),
    )
