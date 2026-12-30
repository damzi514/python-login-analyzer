from collections import defaultdict, deque
import csv
from datetime import datetime, timedelta
from pathlib import Path
import sys


def alerts(rows, threshold=3):
    """Input timestamps are ISO dates and times in UTC."""
    pending = defaultdict(deque)
    for row in sorted(rows, key=lambda r: datetime.fromisoformat(r["time_utc"])):
        now = datetime.fromisoformat(row["time_utc"])
        key = row["user"], row["ip"]
        failures = pending[key]
        while failures and now - failures[0] > timedelta(minutes=5):
            failures.popleft()
        if row["result"] == "fail":
            failures.append(now)
        elif row["result"] == "success":
            if len(failures) >= threshold:
                yield (*key, len(failures), now.isoformat())
            failures.clear()
        else:
            raise ValueError("Expected fail or success")


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["user", "ip", "failures", "success_utc"])
    with Path(__file__).with_name("logins.csv").open(newline="") as source:
        writer.writerows(alerts(csv.DictReader(source)))
