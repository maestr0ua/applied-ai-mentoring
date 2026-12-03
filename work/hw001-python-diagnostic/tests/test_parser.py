import pytest
from request_report.file_parser import read_json
from request_report.request_record import parse_request_list


def test_parse_request_list() -> None:
    test_codes = [
        {"endpoint": "/documents", "status_code": 200, "duration_ms": 10},
    ]

    result = parse_request_list(test_codes)

    assert len(result) == 1
    assert result[0].endpoint == "/documents"
    assert result[0].status_code == 200
    assert result[0].duration_ms == 10


def test_parse_request_mailformed_list(tmp_path) -> None:
    file_path = tmp_path / "empty.json"
    file_path.write_text("{}")

    with pytest.raises(TypeError):
        result = read_json(str(file_path))
        parsed = parse_request_list(result)
        print(parsed)


def test_parse_request_empty_list() -> None:
    test_codes = []

    result = parse_request_list(test_codes)

    assert len(result) == 0


def test_parse_request_broken_endpoint_list() -> None:
    test_codes = [
        {"endpoint": 1, "status_code": "failed str", "duration_ms": 10},
    ]

    with pytest.raises(TypeError):
        result = parse_request_list(test_codes)
        print(result)


def test_parse_request_broken_status_code_list() -> None:
    test_codes = [
        {"endpoint": "/documents", "status_code": "", "duration_ms": 10},
    ]

    with pytest.raises(TypeError):
        result = parse_request_list(test_codes)
        print(result)


def test_parse_request_broken_duration_list() -> None:
    test_codes = [
        {"endpoint": "/documents", "status_code": 200, "duration_ms": ""},
    ]

    with pytest.raises(TypeError):
        result = parse_request_list(test_codes)
        print(result)
