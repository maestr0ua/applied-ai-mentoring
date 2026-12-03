from dataclasses import dataclass


@dataclass(frozen=True)
class ResultRecord:
    total: int
    successful_count: int
    failed_count: int
    status_code_counts: dict[int, int]
    average_duration: float
    slowest_endpoint: str
