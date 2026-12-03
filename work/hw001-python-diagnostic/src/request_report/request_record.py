from dataclasses import dataclass


@dataclass(frozen=True)
class RequestRecord:
    endpoint: str
    status_code: int
    duration_ms: int


def parse_request_list(endpoints: list[dict[str, object]]) -> list[RequestRecord]:
    result: list[RequestRecord] = []
    for endpoint in endpoints:
        if isinstance(endpoint, dict):
            parsed_endpoint = parse_request_record(endpoint)
            result.append(parsed_endpoint)

    return result


def parse_request_record(raw_data: dict[str, object]) -> RequestRecord:
    endpoint = raw_data["endpoint"]
    status_code = raw_data["status_code"]
    duration_ms = raw_data["duration_ms"]

    if not isinstance(endpoint, str):
        raise TypeError("endpoint must be str")
    if not isinstance(status_code, int):
        raise TypeError("status_code must be int")
    if not isinstance(duration_ms, int):
        raise TypeError("duration_ms must be int")

    return RequestRecord(
        endpoint=endpoint,
        status_code=status_code,
        duration_ms=duration_ms,
    )
