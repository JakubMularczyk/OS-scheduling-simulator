import csv
from pathlib import Path

from scheduling.task import Task


def parse_task(row: dict[str, str]) -> Task:

    return Task(
        id=int(row["id"]),
        arrival_time=int(row["arrival_time"]),
        burst_time=int(row["burst_time"]),
    )


def read_tasks(path: Path) -> list[Task]:
    tasks = []
    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            tasks.append(parse_task(row))
    return tasks
