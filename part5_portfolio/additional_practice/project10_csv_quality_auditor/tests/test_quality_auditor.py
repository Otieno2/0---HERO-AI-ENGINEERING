import csv
from pathlib import Path
import pytest

from quality_auditor.core import audit_csv


def write_csv(path: Path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["id", "email", "score"])
        writer.writeheader()
        writer.writerows(rows)


def test_reports_required_duplicate_and_range_findings(tmp_path):
    path = tmp_path / "records.csv"
    write_csv(path, [
        {"id": "1", "email": "A@example.test", "score": "50"},
        {"id": "2", "email": "a@example.test", "score": "110"},
        {"id": "3", "email": "", "score": "oops"},
    ])
    report = audit_csv(path, required_columns=["email"], unique_columns=["email"], case_insensitive_unique_columns=["email"],
                       numeric_ranges={"score": (0, 100)})
    codes = [finding.code for finding in report.findings]
    assert report.rows_checked == 3
    assert "duplicate_key" in codes
    assert "required_blank" in codes
    assert "out_of_range" in codes
    assert "not_numeric" in codes


def test_missing_configured_column_is_reported(tmp_path):
    path = tmp_path / "records.csv"
    path.write_text("id,name\n1,Ada\n", encoding="utf-8")
    report = audit_csv(path, required_columns=["email"])
    assert any(item.code == "missing_column" for item in report.findings)


def test_empty_file_raises_clear_error(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="empty"):
        audit_csv(path)
