from collections import deque


def fifo(pages: list[int], frames: int) -> int:
    """Zwraca liczbę błędów stron."""
    if frames < 1:
        raise ValueError("frames must be at least 1")

    memory = deque()
    faults = 0
    for page in pages:
        if page in memory:
            continue
        faults += 1
        if len(memory) >= frames:
            memory.popleft()
        memory.append(page)
    return faults
