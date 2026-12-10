from __future__ import annotations

import argparse
import json
from pathlib import Path

from .report import build_report
from .reminder import run_reminder
from .storage import add_record, load_records, records_for_date


def load_config(path: str = "config.json") -> dict:
    config_path = Path(path)
    if not config_path.exists():
        return {
            "morning_reminder": "08:50",
            "evening_reminder": "17:50",
            "data_file": "attendance.json",
            "sound": True,
        }
    return json.loads(config_path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(prog="my-cli")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("reminder", help="启动本地打卡提醒")

    clock_in = sub.add_parser("clock-in", help="记录上班打卡")
    clock_in.add_argument("--note", default="")

    clock_out = sub.add_parser("clock-out", help="记录下班打卡")
    clock_out.add_argument("--note", default="")

    sub.add_parser("today", help="查看今日记录")

    report = sub.add_parser("report", help="生成 Markdown 报告")
    report.add_argument("--days", type=int, default=7)
    report.add_argument("--output", default="")

    args = parser.parse_args()
    config = load_config()
    data_file = config.get("data_file", "attendance.json")

    if args.command == "reminder":
        run_reminder(
            config.get("morning_reminder", "08:50"),
            config.get("evening_reminder", "17:50"),
            bool(config.get("sound", True)),
        )
        return

    if args.command in {"clock-in", "clock-out"}:
        record_type = "clock_in" if args.command == "clock-in" else "clock_out"
        record = add_record(data_file, record_type, args.note)
        print(json.dumps(record, ensure_ascii=False, indent=2))
        return

    if args.command == "today":
        items = records_for_date(load_records(data_file))
        print(json.dumps(items, ensure_ascii=False, indent=2))
        return

    if args.command == "report":
        markdown = build_report(load_records(data_file), args.days)
        if args.output:
            Path(args.output).write_text(markdown, encoding="utf-8")
            print(f"报告已写入 {args.output}")
        else:
            print(markdown)


if __name__ == "__main__":
    main()
