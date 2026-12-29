from pathlib import Path

from comparison import compare_page_replacement, compare_schedulers

QUANTUM = 2
FRAME_COUNTS = [3, 4]

CPU_DATA_DIR = Path("data/cpu")
PAGING_DATA_DIR = Path("data/paging")


def main() -> None:
    for path in sorted(CPU_DATA_DIR.glob("*.csv")):
        compare_schedulers(path, QUANTUM)
        print("\n#############################\n")

    for path in sorted(PAGING_DATA_DIR.glob("*.csv")):
        compare_page_replacement(path, FRAME_COUNTS)
        print("\n#############################\n")


if __name__ == "__main__":
    main()
