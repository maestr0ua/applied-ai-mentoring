from json import JSONDecodeError

import pytest
from request_report.file_parser import read_json
from request_report.request_record import parse_request_list


def test_read_not_list(tmp_path) -> None:
    file_path = tmp_path / "empty.json"
    file_path.write_text("{}")

    with pytest.raises(TypeError):
        result = read_json(str(file_path))
        print(result)


def test_read_empty_file(tmp_path) -> None:
    file_path = tmp_path / "empty.json"
    file_path.write_text("")

    with pytest.raises(JSONDecodeError):
        result = read_json(str(file_path))
        print(result)


def test_parse_success_list() -> None:
    test_codes: list[object] = [
        {"endpoint": "/documents", "status_code": 200, "duration_ms": 10},
    ]

    result = parse_request_list(test_codes)
    records = result[0]
    errors = result[1]

    assert len(records) == 1
    assert len(errors) == 0
    assert records[0].endpoint == "/documents"
    assert records[0].status_code == 200
    assert records[0].duration_ms == 10


def test_parse_request_partially_mailformed_list(tmp_path) -> None:
    file_path = tmp_path / "partially_mailformed.json"
    file_path.write_text("""[
    {
        "endpoint": "/documents",
        "status_code": 201,
        "duration_ms": 184
    },
    "",
    {
        "endpoint": "/documents/404",
        "status_code": 404,
        "duration_ms": 35
    },
    {
        "endpoint": "/process",
        "status_code": 202,
        "duration_ms": 246
    }]""")

    raw = read_json(str(file_path))
    result = parse_request_list(raw)
    records = result[0]
    errors = result[1]

    assert len(records) == 3
    assert len(errors) == 1


def test_parse_request_partially_missed_fields(tmp_path) -> None:
    file_path = tmp_path / "partially_mailformed.json"
    file_path.write_text("""[
        {
            "endpoint": "/documents",
            "status_code": 201
        },
        {
            "endpoint": "/documents/404",
            "duration_ms": 35
        },
        {
            "endpoint": "/process",
            "status_code": 202,
            "duration_ms": 246
        }]""")

    result = read_json(str(file_path))
    parsed = parse_request_list(result)
    assert len(parsed[0]) == 1
    assert len(parsed[1]) == 2


def test_parse_request_empty_list() -> None:
    test_codes: list[object] = []

    result = parse_request_list(test_codes)

    records = result[0]
    errors = result[1]

    assert len(records) == 0
    assert len(errors) == 0


def test_parse_request_broken_endpoint_list() -> None:
    test_codes: list[object] = [
        {"endpoint": 1, "status_code": "failed str", "duration_ms": 10},
    ]

    result = parse_request_list(test_codes)

    records = result[0]
    errors = result[1]

    assert len(records) == 0
    assert len(errors) == 1


def test_parse_request_broken_status_code_list() -> None:
    test_codes: list[object] = [
        {"endpoint": "/documents", "status_code": "", "duration_ms": 10},
    ]

    result = parse_request_list(test_codes)

    records = result[0]
    errors = result[1]

    assert len(records) == 0
    assert len(errors) == 1


def test_parse_request_broken_duration_list() -> None:
    test_codes: list[object] = [
        {"endpoint": "/documents", "status_code": 200, "duration_ms": ""},
    ]

    result = parse_request_list(test_codes)

    records = result[0]
    errors = result[1]

    assert len(records) == 0
    assert len(errors) == 1
