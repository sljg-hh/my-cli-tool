from datetime import date

from my_cli.report import build_report
from my_cli.storage import add_record, load_records, records_for_date


def test_add_and_filter_records(tmp_path):
    path = tmp_path / "attendance.json"
    add_record(path, "clock_in", "到岗", )
    add_record(path, "clock_out", "下班")

    records = load_records(path)
    today = date.today().isoformat()
    assert len(records) == 2
    assert all(item["date"] == today for item in records)
    assert len(records_for_date(records)) == 2


def test_report_contains_records(tmp_path):
    path = tmp_path / "attendance.json"
    add_record(path, "clock_in", "到岗")
    markdown = build_report(load_records(path), days=7)
    assert "上班" in markdown
    assert "到岗" in markdown
