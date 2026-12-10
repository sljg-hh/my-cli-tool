from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path
from typing import Any


def load_records(path: str | Path) -> list[dict[str, Any]]:
    file_path = Path(path)
    if not file_path.exists():
        return []
    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []
    return data if isinstance(data, list) else []


def save_records(path: str | Path, records: list[dict[str, Any]]) -> None:
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(
        json.dumps(records, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def add_record(
    path: str | Path,
    record_type: str,
    note: str = "",
    now: datetime | None = None,
) -> dict[str, Any]:
    current = now or datetime.now()
    records = load_records(path)
    record = {
        "date": current.date().isoformat(),
        "type": record_type,
        "time": current.strftime("%H:%M:%S"),
        "note": note,
    }
    records.append(record)
    save_records(path, records)
    return record


def records_for_date(
    records: list[dict[str, Any]], target_date: date | None = None
) -> list[dict[str, Any]]:
    day = (target_date or date.today()).isoformat()
    return [item for item in records if item.get("date") == day]
