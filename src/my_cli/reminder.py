from __future__ import annotations

import sys
from datetime import datetime, time
from time import sleep
from typing import Callable


def notify(title: str, message: str, sound: bool = True) -> None:
    """Show a Windows toast-like message box. This does not interact with attendance systems."""
    if sys.platform != "win32":
        print(f"[{title}] {message}")
        return

    try:
        import winsound
        import ctypes

        if sound:
            winsound.MessageBeep(winsound.MB_OK)
        ctypes.windll.user32.MessageBoxW(0, message, title, 0x40)
    except Exception:
        print(f"[{title}] {message}")


def parse_time(value: str) -> time:
    return datetime.strptime(value, "%H:%M").time()


def run_reminder(
    morning: str,
    evening: str,
    sound: bool = True,
    now_func: Callable[[], datetime] = datetime.now,
    sleep_func: Callable[[float], None] = sleep,
) -> None:
    morning_time = parse_time(morning)
    evening_time = parse_time(evening)
    fired: set[str] = set()

    print(f"提醒已启动：上班 {morning}，下班 {evening}。按 Ctrl+C 退出。")
    while True:
        current = now_func()
        today = current.date().isoformat()
        current_time = current.time().replace(second=0, microsecond=0)

        morning_key = f"{today}:morning"
        evening_key = f"{today}:evening"

        if current_time >= morning_time and morning_key not in fired:
            notify("打卡提醒", "请确认已完成上班打卡。", sound)
            fired.add(morning_key)

        if current_time >= evening_time and evening_key not in fired:
            notify("打卡提醒", "请确认已完成下班打卡。", sound)
            fired.add(evening_key)

        # 跨天后清理旧日期标记。
        fired = {key for key in fired if key.startswith(today + ":")}
        sleep_func(30)
