from __future__ import annotations

from datetime import date, timedelta
from collections import defaultdict

from .storage import records_for_date


def build_report(records: list[dict], days: int = 7) -> str:
    end = date.today()
    start = end - timedelta(days=max(days - 1, 0))
    grouped: dict[str, list[dict]] = defaultdict(list)

    for item in records:
        item_date = item.get("date", "")
        try:
            day = date.fromisoformat(item_date)
        except ValueError:
            continue
        if start <= day <= end:
            grouped[item_date].append(item)

    lines = [f"# 打卡记录报告（{start.isoformat()} 至 {end.isoformat()}）", ""]
    for offset in range((end - start).days + 1):
        day = (start + timedelta(days=offset)).isoformat()
        items = grouped.get(day, [])
        if not items:
            continue
        lines.append(f"## {day}")
        lines.append("")
        lines.append("| 类型 | 时间 | 备注 |")
        lines.append("| --- | --- | --- |")
        for item in sorted(items, key=lambda x: x.get("time", "")):
            label = "上班" if item.get("type") == "clock_in" else "下班"
            note = str(item.get("note", "")).replace("|", "\\|")
            lines.append(f"| {label} | {item.get('time', '')} | {note} |")
        lines.append("")

    if len(lines) == 2:
        lines.append("暂无记录。")
    return "\n".join(lines)
