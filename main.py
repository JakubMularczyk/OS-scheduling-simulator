from pathlib import Path

from scheduling.fcfs import fcfs
from scheduling.metrics import compute_metrics
from scheduling.round_robin import round_robin
from scheduling.sjf import sjf
from scheduling.task_reader import read_tasks

QUANTUM = 2


CPU_DATA_DIR = Path("data/cpu")


def compare_schedulers(path: Path) -> None:

    print(f"DATA: {path.name}")

    tasks = read_tasks(path)

    results = {
        "FCFS": fcfs(tasks),
        "SJF": sjf(tasks),
        "Round-Robin": round_robin(tasks, quantum=QUANTUM),
    }

    print(f"{'algorithm':<12}{'waiting':>12}{'turnaround':>12}")
    for name, slices in results.items():
        metrics = compute_metrics(tasks, slices)
        print(
            f"{name:<12}"
            f"{metrics.avg_waiting_time:>12.2f}"
            f"{metrics.avg_turnaround_time:>12.2f}"
        )


def main() -> None:

    for path in sorted(CPU_DATA_DIR.glob("*.csv")):
        compare_schedulers(path)
        print()
        print("#############################")
        print()


if __name__ == "__main__":
    main()
