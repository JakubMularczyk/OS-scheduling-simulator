from scheduling.task import Task, Slice


def fcfs(tasks: list[Task]) -> list[Slice]:
    now = 0
    entries = []
    for task in sorted(tasks, key=lambda t: t.arrival_time):
        if task.arrival_time > now:
            now = task.arrival_time

        end = now + task.burst_time
        entries.append(Slice(task.id, now, end))
        now = end
    return entries


