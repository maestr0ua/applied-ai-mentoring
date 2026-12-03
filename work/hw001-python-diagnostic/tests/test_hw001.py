from request_report.main import summary
from request_report.request_record import RequestRecord


def test_empty_summary_dict() -> None:
    output_summary = summary([])

    assert output_summary.total == 0
    assert output_summary.successful_count == 0
    assert output_summary.failed_count == 0
    assert len(output_summary.status_code_counts) == 0
    assert output_summary.average_duration == 0.0
    assert output_summary.slowest_endpoint == "None"


def test_summary_dict() -> None:
    test_codes = [
        RequestRecord(endpoint="/documents", status_code=201, duration_ms=10),
        RequestRecord(endpoint="/documents/42", status_code=200, duration_ms=20),
        RequestRecord(endpoint="/documents/404", status_code=404, duration_ms=60),
        RequestRecord(endpoint="/documents/404", status_code=300, duration_ms=60),
    ]

    output_summary = summary(test_codes)

    assert output_summary.total == 4
    assert output_summary.successful_count == 2
    assert output_summary.failed_count == 2
    assert output_summary.status_code_counts == {201: 1, 200: 1, 404: 1, 300: 1}
    assert output_summary.average_duration == 37.5
    assert output_summary.slowest_endpoint == "/documents/404"
