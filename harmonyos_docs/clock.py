"""Timestamps used in snapshot metadata and reports."""

from datetime import datetime, timedelta, timezone

SHANGHAI = timezone(timedelta(hours=8))


def now_shanghai() -> datetime:
    return datetime.now(SHANGHAI)


def iso_shanghai(dt: datetime | None = None) -> str:
    dt = dt or now_shanghai()
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=SHANGHAI)
    return dt.astimezone(SHANGHAI).isoformat()


def label_shanghai(dt: datetime | None = None) -> str:
    dt = dt or now_shanghai()
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=SHANGHAI)
    return (
        dt.astimezone(SHANGHAI).strftime("%Y-%m-%d %H:%M:%S")
        + " (Asia/Shanghai, UTC+8)"
    )
