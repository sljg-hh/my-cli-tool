# my-cli-tool

一个合规的本地打卡提醒与记录 CLI。

> 本工具不会登录考勤系统、伪造定位、绕过验证或自动提交考勤。它只负责提醒、记录和汇总，实际打卡由用户本人完成。

## 功能

- 按上班/下班时间发送 Windows 桌面提醒和提示音
- 手动记录 `clock-in` / `clock-out`
- 查看今日记录
- 生成指定日期范围的 Markdown 日报/月报
- 数据保存在本地 JSON 文件中

## 安装

```bash
pip install -e .
```

## 配置

在当前目录创建 `config.json`：

```json
{
  "morning_reminder": "08:50",
  "evening_reminder": "17:50",
  "data_file": "attendance.json",
  "sound": true
}
```

## 使用

```bash
# 启动定时提醒（保持终端运行）
my-cli reminder

# 手动记录上班打卡
my-cli clock-in --note "已到岗"

# 手动记录下班打卡
my-cli clock-out --note "已完成当日工作"

# 查看今日记录
my-cli today

# 生成最近 7 天报告
my-cli report --days 7
```

## 数据格式

```json
[
  {
    "date": "2026-12-10",
    "type": "clock_in",
    "time": "08:55:12",
    "note": "已到岗"
  }
]
```

## 合规说明

请勿将本工具用于：

- 代打卡或虚假考勤；
- 伪造地理位置、设备信息或时间；
- 绕过公司考勤系统的安全验证；
- 未经授权获取他人账号、Cookie、Token 或考勤数据。
