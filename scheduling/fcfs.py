from scheduling.task import Slice, Task


def fcfs(tasks: list[Task]) -> list[Slice]:
    now = 0
    slices = [] = []
    for task in sorted(tasks, key=lambda t: t.arrival_time):
        now = max(now, task.arrival_time)

        end = now + task.burst_time
        slices.append(Slice(task.id, now, end))
        now = end
    return slices
