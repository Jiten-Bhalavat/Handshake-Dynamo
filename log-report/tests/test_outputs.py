import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def _expected():
    """Recompute ground truth directly from the access log."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    top = paths.most_common(1)[0][0]
    # All paths tied for the max count are acceptable answers.
    top_count = paths[top]
    top_choices = {p for p, c in paths.items() if c == top_count}
    return total, len(ips), top_choices


def _load():
    """Load report.json, failing clearly if it is missing or not valid JSON."""
    assert REPORT.exists(), "no /app/report.json found"
    assert REPORT.stat().st_size > 0, "/app/report.json is empty"
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: report.json exists and is a single valid JSON object."""
    data = _load()
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_total_requests():
    """Criterion 2: total_requests matches the request-line count in the log."""
    data = _load()
    total, _, _ = _expected()
    assert data.get("total_requests") == total, (
        f"total_requests should be {total}, got {data.get('total_requests')!r}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips matches the distinct client IP count in the log."""
    data = _load()
    _, uniq, _ = _expected()
    assert data.get("unique_ips") == uniq, (
        f"unique_ips should be {uniq}, got {data.get('unique_ips')!r}"
    )


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path in the log."""
    data = _load()
    _, _, top_choices = _expected()
    assert data.get("top_path") in top_choices, (
        f"top_path should be one of {sorted(top_choices)}, got {data.get('top_path')!r}"
    )
