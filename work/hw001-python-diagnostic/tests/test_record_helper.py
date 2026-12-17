from request_report.record_helper import (
    count_successful,
    durations_ms,
    failed_endpoints,
    get_average_duration,
    get_slowest_endpoint,
    successful_endpoints,
    to_code_counts,
)
from request_report.request_record import RequestRecord


# count_successful
def test_count_successful_with_mixed_statuses() -> None:
    status_codes = [200, 201, 299, 300, 404]
    result = count_successful(status_codes)
    assert result == 3


def test_empty_list() -> None:
    result = count_successful([])
    assert result == 0


def test_failed_statuses() -> None:
    status_codes = [400, 401, 402, 403, 404]
    result = count_successful(status_codes)
    assert result == 0


# successful_endpoints
def test_successful_endpoints() -> None:
    test_codes = [
        RequestRecord(endpoint="", status_code=200, duration_ms=10),
        RequestRecord(endpoint="", status_code=201, duration_ms=20),
        RequestRecord(endpoint="", status_code=400, duration_ms=30),
    ]

    result = len(successful_endpoints(test_codes))

    assert result == 2


def test_successful_endpoints_empty() -> None:
    test_codes = []

    result = len(successful_endpoints(test_codes))

    assert result == 0


# durations_ms
def test_failed_endpoints_empty() -> None:
    test_codes = []

    result = len(failed_endpoints(test_codes))

    assert result == 0


def test_failed_endpoints() -> None:
    test_codes = [
        RequestRecord(endpoint="", status_code=200, duration_ms=10),
        RequestRecord(endpoint="", status_code=201, duration_ms=20),
        RequestRecord(endpoint="", status_code=400, duration_ms=30),
    ]

    result = len(failed_endpoints(test_codes))

    assert result == 1


# durations_ms
def test_durations_ms() -> None:
    test_codes = [
        RequestRecord(endpoint="", status_code=200, duration_ms=10),
        RequestRecord(endpoint="", status_code=201, duration_ms=20),
        RequestRecord(endpoint="", status_code=400, duration_ms=30),
    ]

    result: list[int] = durations_ms(test_codes)

    assert result == [10, 20, 30]


def test_durations_ms_empty() -> None:
    test_codes = []

    result: list[int] = durations_ms(test_codes)

    assert result == []


# get_average_duration
def test_get_average_duration() -> None:
    test_codes = [
        RequestRecord(endpoint="", status_code=200, duration_ms=10),
        RequestRecord(endpoint="", status_code=201, duration_ms=20),
        RequestRecord(endpoint="", status_code=400, duration_ms=30),
    ]

    result = get_average_duration(test_codes)

    assert result == 20.0


def test_get_average_duration_empty() -> None:
    test_codes = []

    result = get_average_duration(test_codes)

    assert result == 0.0


# get_slowest_endpoint
def test_get_slowest_endpoint() -> None:
    test_codes = [
        RequestRecord(endpoint="endpoint1", status_code=200, duration_ms=10),
        RequestRecord(endpoint="endpoint2", status_code=201, duration_ms=20),
        RequestRecord(endpoint="endpoint3", status_code=400, duration_ms=30),
    ]

    result = get_slowest_endpoint(test_codes)

    assert result == "endpoint3"


def test_get_slowest_endpoint_empty() -> None:
    test_codes = []

    result = get_slowest_endpoint(test_codes)

    assert result == "None"


# to_code_counts
def test_to_code_counts() -> None:
    test_codes = [
        RequestRecord(endpoint="endpoint1", status_code=200, duration_ms=10),
        RequestRecord(endpoint="endpoint2", status_code=201, duration_ms=20),
        RequestRecord(endpoint="endpoint3", status_code=400, duration_ms=30),
        RequestRecord(endpoint="endpoint11", status_code=200, duration_ms=30),
    ]

    correct_result: dict[int, int] = {200: 2, 201: 1, 400: 1}

    result = to_code_counts(test_codes)

    assert result == correct_result


def test_to_code_counts_empty() -> None:
    test_codes = []

    result = to_code_counts(test_codes)

    assert result == {}
