import csv
from pathlib import Path


def parse_page(row: dict[str, str]) -> int:
    return int(row["page"])


def read_pages(path: Path) -> list[int]:
    pages = []
    with open(path, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            pages.append(parse_page(row))

    return pages
