"""Reconstruct a timeline from synthetic audit records. Python 3.9+."""
from datetime import datetime, timezone

EVENTS = [
    ("2026-04-12T12:00:02+03:00", "web", "report downloaded"),
    ("2026-04-12T09:00:04+00:00", "auth", "session revoked"),
    ("2026-04-12T04:59:58-04:00", "auth", "session opened"),
]


def to_utc(timestamp):
    instant = datetime.fromisoformat(timestamp)
    if instant.utcoffset() is None:
        raise ValueError("Missing UTC offset in " + timestamp)
    return instant.astimezone(timezone.utc)


def timeline(events):
    """Keep the input order for records with equal timestamps."""
    rows = [(to_utc(ts), source, event) for ts, source, event in events]
    return sorted(rows, key=lambda row: row[0])


if __name__ == "__main__":
    for instant, source, event in timeline(EVENTS):
        print(f"{instant:%Y-%m-%d %H:%M:%S}Z  {source:<4}  {event}")
