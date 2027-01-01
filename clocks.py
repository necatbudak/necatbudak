"""Exercise local clock comparisons across 729 pairs of UTC offsets."""
from datetime import datetime, timedelta, timezone
from timeline import timeline

OFFSETS = range(-12, 15)


def compare_clocks():
    start = datetime(2026, 4, 12, 9, 0, 2, tzinfo=timezone.utc)
    end = start + timedelta(seconds=2)
    for web in OFFSETS:
        for auth in OFFSETS:
            a = start.astimezone(timezone(timedelta(hours=web)))
            b = end.astimezone(timezone(timedelta(hours=auth)))
            rows = timeline([(b.isoformat(), "auth", "revoked"),
                             (a.isoformat(), "web", "downloaded")])
            if rows != [(start, "web", "downloaded"), (end, "auth", "revoked")]:
                raise AssertionError((web, auth, rows))
            yield web, auth, a.replace(tzinfo=None) > b.replace(tzinfo=None)


if __name__ == "__main__":
    results = list(compare_clocks())
    print(f"{len(results)} pairs verified in UTC")
    print(f"{sum(row[2] for row in results)} reversed without offsets")
