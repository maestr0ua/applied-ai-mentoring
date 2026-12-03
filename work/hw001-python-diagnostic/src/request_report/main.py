import sys
from dataclasses import asdict
from json import JSONDecodeError

from request_report.file_parser import (
    read_json,
    to_json,
)
from request_report.request_record import RequestRecord, parse_request_list
from request_report.result_record import ResultRecord


def is_successful(code: int) -> bool:
    return 200 <= code <= 299


def count_successful(status_codes: list[int]) -> int:
    count = 0
    for status_code in status_codes:
        if is_successful(status_code):
            count += 1
    return count


def summary(endpoints: list[RequestRecord]) -> ResultRecord:
    total: int = len(endpoints)
    successful_count: int = 0
    failed_count: int = 0
    status_code_counts: dict[int, int] = {}
    durations: list[int] = []
    slowest_endpoint: RequestRecord | None = None
    average_duration: float = 0.0

    if len(endpoints) > 0:
        slowest_endpoint = endpoints[0]
        for endpoint in endpoints:
            if is_successful(endpoint.status_code):
                successful_count += 1
            else:
                failed_count += 1

            durations.append(endpoint.duration_ms)

            if (
                slowest_endpoint is None
                or slowest_endpoint.duration_ms < endpoint.duration_ms
            ):
                slowest_endpoint = endpoint

            if endpoint.status_code not in status_code_counts:
                status_code_counts[endpoint.status_code] = 1
            else:
                status_code_counts[endpoint.status_code] += 1

        if len(durations) > 0:
            average_duration = sum(durations) / len(durations)

    return ResultRecord(
        total=total,
        successful_count=successful_count,
        failed_count=failed_count,
        status_code_counts=status_code_counts,
        average_duration=round(average_duration, 2),
        slowest_endpoint=slowest_endpoint.endpoint
        if slowest_endpoint is not None
        else "None",
    )


def main() -> None:
    if len(sys.argv) < 2:
        print("No arguments provided", file=sys.stderr)
        sys.exit(1)

    path: str = sys.argv[1]

    if not (path.endswith(".json")):
        print("Input file must be .json", file=sys.stderr)
        sys.exit(1)

    try:
        raw_data = read_json(path)
        endpoints = parse_request_list(raw_data)
    except JSONDecodeError:
        print("Cannot read file", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("File not found: " + path, file=sys.stderr)
        sys.exit(1)

    try:
        result = summary(endpoints)
    except TypeError:
        print("Cannot summarize", file=sys.stderr)
        sys.exit(1)

    print(to_json(asdict(result)))


if __name__ == "__main__":
    main()
