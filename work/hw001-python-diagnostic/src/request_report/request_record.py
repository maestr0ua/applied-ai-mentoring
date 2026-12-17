from dataclasses import dataclass

from request_report.errors import RequestParseError


@dataclass(frozen=True)
class RequestRecord:
    endpoint: str
    status_code: int
    duration_ms: int


def parse_request_list(raw_list: list[object]) -> tuple[list[RequestRecord], list[str]]:
    records: list[RequestRecord] = []
    errors: list[str] = []
    for i, item in enumerate(raw_list):
        if not isinstance(item, dict):
            errors.append(f"[{i}] not a dict")
            continue
        try:
            records.append(parse_request_record(item))
        except RequestParseError as e:
            errors.append(f"[{i}] {e}")

    return records, errors


def parse_request_record(raw: dict[str, object]) -> RequestRecord:
    if "endpoint" not in raw:
        raise RequestParseError("missing endpoint")

    endpoint = raw["endpoint"]

    if "status_code" not in raw:
        raise RequestParseError("missing status_code")

    status_code = raw["status_code"]

    if "duration_ms" not in raw:
        raise RequestParseError("missing duration_ms")

    duration_ms = raw["duration_ms"]

    if not isinstance(endpoint, str):
        raise RequestParseError("endpoint must be str")
    if not isinstance(status_code, int):
        raise RequestParseError("status_code must be int")
    if not isinstance(duration_ms, int):
        raise RequestParseError("duration_ms must be int")

    return RequestRecord(
        endpoint=endpoint,
        status_code=status_code,
        duration_ms=duration_ms,
    )
