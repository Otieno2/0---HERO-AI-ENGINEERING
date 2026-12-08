from __future__ import annotations

import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Mapping


@dataclass(frozen=True)
class Finding:
    row_number: int
    column: str
    code: str
    message: str


@dataclass(frozen=True)
class AuditReport:
    rows_checked: int
    findings: tuple[Finding, ...]

    @property
    def passed(self) -> bool:
        return not self.findings

    def to_dict(self) -> dict:
        return {
            "rows_checked": self.rows_checked,
            "passed": self.passed,
            "findings": [asdict(item) for item in self.findings],
        }


def audit_csv(
    path: str | Path,
    *,
    required_columns: Iterable[str] = (),
    unique_columns: Iterable[str] = (),
    case_insensitive_unique_columns: Iterable[str] = (),
    numeric_ranges: Mapping[str, tuple[float, float]] | None = None,
) -> AuditReport:
    """Inspect a CSV without modifying it. Row numbers include the header row."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(path)

    findings: list[Finding] = []
    numeric_ranges = numeric_ranges or {}
    required = set(required_columns)
    unique = tuple(unique_columns)
    case_insensitive_unique = set(case_insensitive_unique_columns)

    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        headers = reader.fieldnames
        if not headers:
            raise ValueError("CSV file is empty or has no header row")
        if len(headers) != len(set(headers)):
            raise ValueError("CSV contains duplicate column names")

        header_set = set(headers)
        for name in sorted(required | set(unique) | set(numeric_ranges)):
            if name not in header_set:
                findings.append(Finding(1, name, "missing_column", "Configured column is absent from the CSV header"))

        active_required = required & header_set
        active_unique = tuple(name for name in unique if name in header_set)
        active_ranges = {name: bounds for name, bounds in numeric_ranges.items() if name in header_set}
        seen: dict[tuple[str, ...], int] = {}
        rows_checked = 0

        for row in reader:
            rows_checked += 1
            row_number = reader.line_num
            if None in row:
                findings.append(Finding(row_number, "", "extra_fields", "Row has more fields than the header"))
            for name in active_required:
                value = (row.get(name) or "").strip()
                if not value:
                    findings.append(Finding(row_number, name, "required_blank", "Required value is blank"))

            if active_unique:
                values = tuple(
                    ((row.get(name) or "").strip().casefold()
                     if name in case_insensitive_unique else (row.get(name) or "").strip())
                    for name in active_unique
                )
                if all(values):
                    if values in seen:
                        findings.append(Finding(row_number, ",".join(active_unique), "duplicate_key",
                                                f"Unique key duplicates row {seen[values]}"))
                    else:
                        seen[values] = row_number

            for name, (minimum, maximum) in active_ranges.items():
                raw = (row.get(name) or "").strip()
                if not raw:
                    continue
                try:
                    numeric = float(raw)
                except ValueError:
                    findings.append(Finding(row_number, name, "not_numeric", "Value is not a number"))
                    continue
                if numeric < minimum or numeric > maximum:
                    findings.append(Finding(row_number, name, "out_of_range",
                                            f"Value must be between {minimum} and {maximum}"))

            if None not in row and any((value or "").strip() for value in row.values()):
                # DictReader places short rows under None only for extra fields; missing trailing
                # fields are represented as None values under their column names.
                missing_values = [key for key, value in row.items() if key is not None and value is None]
                if missing_values:
                    findings.append(Finding(row_number, ",".join(missing_values), "short_row",
                                            "Row has fewer fields than the header"))

    return AuditReport(rows_checked=rows_checked, findings=tuple(findings))
