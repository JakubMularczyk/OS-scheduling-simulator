from pathlib import Path

from paging.fifo import fifo
from paging.lru import lru
from paging.page_reader import read_pages
from scheduling.fcfs import fcfs
from scheduling.metrics import compute_metrics
from scheduling.round_robin import round_robin
from scheduling.sjf import sjf
from scheduling.task_reader import read_tasks


def compare_schedulers(path: Path, quantum: int) -> None:

    print(f"DATA: {path.name}")
    tasks = read_tasks(path)

    results = {
        "FCFS": fcfs(tasks),
        "SJF": sjf(tasks),
        "Round-Robin": round_robin(tasks, quantum=quantum),
    }

    print(f"{'algorithm':<12}{'waiting':>12}{'turnaround':>12}")
    for name, slices in results.items():
        metrics = compute_metrics(tasks, slices)
        print(
            f"{name:<12}"
            f"{metrics.avg_waiting_time:>12.2f}"
            f"{metrics.avg_turnaround_time:>12.2f}"
        )


def compare_page_replacement(path: Path, frame_counts: list[int]) -> None:

    print(f"DATA: {path.name}")
    pages = read_pages(path)

    print(f"{'frames':<12}{'FIFO':>12}{'LRU':>12}")
    for frames in frame_counts:
        fifo_faults = fifo(pages, frames)
        lru_faults = lru(pages, frames)
        print(f"{frames:<12}{fifo_faults:>12}{lru_faults:>12}")
