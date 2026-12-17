from request_report.request_record import RequestRecord


def is_successful(code: int) -> bool:
    return 200 <= code <= 299


def count_successful(status_codes: list[int]) -> int:
    count = 0
    for status_code in status_codes:
        if is_successful(status_code):
            count += 1
    return count


def successful_endpoints(records: list[RequestRecord]) -> list[RequestRecord]:
    return [r for r in records if is_successful(r.status_code)]


def failed_endpoints(records: list[RequestRecord]) -> list[RequestRecord]:
    return [r for r in records if not is_successful(r.status_code)]


def durations_ms(records: list[RequestRecord]) -> list[int]:
    return [r.duration_ms for r in records]


def get_average_duration(records: list[RequestRecord]) -> float:
    if len(records) == 0:
        return 0.0
    else:
        return round(sum(r.duration_ms for r in records) / len(records), 2)


def get_slowest_endpoint(records: list[RequestRecord]) -> str:
    if len(records) == 0:
        return "None"
    else:
        return max(records, key=lambda r: r.duration_ms).endpoint


def to_code_counts(records: list[RequestRecord]) -> dict[int, int]:
    status_code_counts: dict[int, int] = {}
    for r in records:
        if r.status_code not in status_code_counts:
            status_code_counts[r.status_code] = 1
        else:
            status_code_counts[r.status_code] += 1

    return status_code_counts
