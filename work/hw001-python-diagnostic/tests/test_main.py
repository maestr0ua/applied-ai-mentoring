from request_report.main import count_successful


def test_count_successful_with_mixed_statuses() -> None:
    status_codes = [200, 201, 299, 300, 404]
    result = count_successful(status_codes)
    assert result == 3
