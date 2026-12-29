from collections import deque

from scheduling.task import Slice, Task


def round_robin(tasks: list[Task], quantum: int) -> list[Slice]:
    if quantum < 1:
        raise ValueError("quantum must be at least 1")

    waiting = sorted(tasks, key=lambda task: (task.arrival_time, task.id))
    remaining = {task.id: task.burst_time for task in tasks}
    slices = []
    queue = deque()
    now = 0
    next_index = 0
    n = len(waiting)
    while queue or next_index < n:
        if not queue:
            task = waiting[next_index]
            now = max(now, task.arrival_time)
            queue.append(task)
            next_index += 1
        task = queue.popleft()
        run_time = min(remaining[task.id], quantum)
        end_time = now + run_time
        slices.append(Slice(task.id, now, end_time))
        remaining[task.id] -= run_time
        now = end_time
        while next_index < n and waiting[next_index].arrival_time <= now:
            queue.append(waiting[next_index])
            next_index += 1
        if remaining[task.id]:
            queue.append(task)
    return slices


tasks = [
    Task(id=1, arrival_time=0, burst_time=5),
    Task(id=2, arrival_time=1, burst_time=3),
    Task(id=3, arrival_time=2, burst_time=1),
]
