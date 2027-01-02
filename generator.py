import csv
import random
from pathlib import Path

from config import FILE_COUNT, PAGE_COUNT, SEED, TASK_COUNT


def generate_tasks(rng: random.Random) -> list[dict[str, int]]:

    rows = []
    for task_id in range(1, TASK_COUNT + 1):
        rows.append(
            {
                "id": task_id,
                "arrival_time": rng.randint(0, 30),
                "burst_time": rng.randint(1, 10),
            }
        )
    return rows


def generate_pages(rng: random.Random) -> list[dict[str, int]]:
    rows = []
    for _ in range(PAGE_COUNT):
        if rng.random() < 0.8:
            page = rng.randint(1, 3)
        else:
            page = rng.randint(4, 20)
        rows.append({"page": page})
    return rows


def write_csv(path: Path, rows: list[dict[str, int]]) -> None:

    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:

    rng = random.Random(SEED)
    for number in range(1, FILE_COUNT + 1):
        write_csv(Path(f"data/cpu/random_{number:02}.csv"), generate_tasks(rng))
    for number in range(1, FILE_COUNT + 1):
        write_csv(Path(f"data/paging/random_{number:02}.csv"), generate_pages(rng))


if __name__ == "__main__":
    main()
