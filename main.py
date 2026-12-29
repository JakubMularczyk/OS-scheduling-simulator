from scheduling.fcfs import fcfs
from scheduling.sjf import sjf
from scheduling.round_robin import round_robin
from scheduling.metrics import compute_metrics
from scheduling.task_reader import read_tasks

QUANTUM = 2


def main() -> None:
    tasks = read_tasks("data/example.csv")

    results = {
        "FCFS": fcfs(tasks),
        "SJF": sjf(tasks),
        "ROUND-ROBIN": round_robin(tasks,quantum=QUANTUM),
    }

    print(f"{'algorithm':<12}{'waiting':>12}{'turnaround':>12}")
    for name, slices in results.items():
        metrics = compute_metrics(tasks, slices)
        print(
            f"{name:<12}"
            f"{metrics.avg_waiting_time:>12.2f}"
            f"{metrics.avg_turnaround_time:>12.2f}"
        )


if __name__ == "__main__":
    main()