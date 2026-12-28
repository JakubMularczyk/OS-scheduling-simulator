from scheduling.task import Task, Slice


def sjf(tasks: list[Task]) -> list[Slice]:
    waiting = sorted(tasks, key=lambda task: task.arrival_time)
    slices = []
    now = 0
    while waiting:
        ready = [task for task in waiting if task.arrival_time <= now]
        if not ready:
            now = waiting[0].arrival_time
            continue
        task = min(
            ready, key=lambda task: (task.burst_time, task.arrival_time, task.id)
        )
        waiting.remove(task)
        end = now + task.burst_time
        slices.append(Slice(task.id, now, end))
        now = end
    return slices
