import random

from generator import generate_pages, generate_tasks


def test_same_seed_gives_same_data():
    assert generate_tasks(random.Random(1)) == generate_tasks(random.Random(1))
    assert generate_pages(random.Random(1)) == generate_pages(random.Random(1))


def test_generated_tasks_are_valid():
    rows = generate_tasks(random.Random(1))

    assert len({row["id"] for row in rows}) == len(rows)
    assert all(row["arrival_time"] >= 0 for row in rows)
    assert all(row["burst_time"] >= 1 for row in rows)
