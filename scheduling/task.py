from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    id: int
    arrival_time: int
    burst_time: int


@dataclass(frozen=True)
class Slice:
    task_id: int
    start_time: int
    end_time: int
