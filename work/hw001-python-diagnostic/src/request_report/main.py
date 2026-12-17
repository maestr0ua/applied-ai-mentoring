import sys
from dataclasses import asdict
from json import JSONDecodeError

from request_report.file_parser import (
    read_json,
    to_json,
)
from request_report.record_helper import (
    failed_endpoints,
    get_average_duration,
    get_slowest_endpoint,
    successful_endpoints,
    to_code_counts,
)
from request_report.request_record import RequestRecord, parse_request_list
from request_report.result_record import ResultRecord


def summary(endpoints: list[RequestRecord]) -> ResultRecord:
    return ResultRecord(
        total=len(endpoints),
        successful_count=len(successful_endpoints(endpoints)),
        failed_count=len(failed_endpoints(endpoints)),
        status_code_counts=to_code_counts(endpoints),
        average_duration=get_average_duration(endpoints),
        slowest_endpoint=get_slowest_endpoint(endpoints),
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
    except JSONDecodeError:
        print("Cannot read file", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("File not found: " + path, file=sys.stderr)
        sys.exit(1)
    except TypeError as e:
        print(e, file=sys.stderr)
        sys.exit(1)

    endpoints = parse_request_list(raw_data)
    if len(endpoints[1]) > 0:
        print(endpoints[1], file=sys.stderr)

    try:
        result = summary(endpoints[0])
    except TypeError:
        print("Cannot summarize", file=sys.stderr)
        sys.exit(1)

    print(to_json(asdict(result)))


if __name__ == "__main__":
    main()
