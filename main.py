from comparison import compare_page_replacement, compare_schedulers
from config import CPU_DATA_DIR, FRAME_COUNTS, PAGING_DATA_DIR, QUANTUM


def main() -> None:
    for path in sorted(CPU_DATA_DIR.glob("*.csv")):
        compare_schedulers(path, QUANTUM)
        print("\n#############################\n")

    for path in sorted(PAGING_DATA_DIR.glob("*.csv")):
        compare_page_replacement(path, FRAME_COUNTS)
        print("\n#############################\n")


if __name__ == "__main__":
    main()
