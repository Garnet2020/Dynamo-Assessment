import json
import re
from collections import Counter
from pathlib import Path
from typing import Any


INPUT_PATH = Path("/app/access.log")
OUTPUT_PATH = Path("/app/report.json")

# Matches the exact Apache-style format described in instruction.md:
#   <client_ip> <remote_ident> <remote_user> [<timestamp>] "<method> <path> <protocol>" <status_code> <response_size>
LOG_PATTERN = re.compile(
    r"^(?P<ip>\S+)\s+\S+\s+\S+\s+\[[^\]]+\]\s+"
    r'"(?P<method>GET|POST|PUT|DELETE|HEAD|PATCH)\s+'
    r"(?P<path>\S+)\s+HTTP/\d(?:\.\d)?\"\s+\d{3}\s+\S+$"
)


def load_report() -> Any:
    with OUTPUT_PATH.open("r", encoding="utf-8") as report_file:
        return json.load(report_file)


def parse_access_log() -> list[tuple[str, str]]:
    """Return (client_ip, path) for every valid line in /app/access.log."""
    entries: list[tuple[str, str]] = []

    with INPUT_PATH.open("r", encoding="utf-8") as log_file:
        for raw_line in log_file:
            line = raw_line.strip()
            if not line:
                continue

            match = LOG_PATTERN.match(line)
            if match:
                entries.append((match.group("ip"), match.group("path")))

    return entries


def expected_top_path(entries: list[tuple[str, str]]) -> str:
    """Return the most frequent path, breaking ties by first appearance."""
    path_counts = Counter(path for _, path in entries)
    highest_count = max(path_counts.values())

    for _, path in entries:
        if path_counts[path] == highest_count:
            return path

    raise AssertionError("No valid paths were found in the access log")


def test_criterion_1_report_file_exists() -> None:
    """Success criterion 1: create the output file at /app/report.json."""
    assert OUTPUT_PATH.is_file(), "/app/report.json was not created"


def test_criterion_2_report_schema_and_types() -> None:
    """Success criterion 2: /app/report.json is a JSON object containing exactly
    the required fields with the required types."""
    report = load_report()

    assert isinstance(report, dict), "the report must be a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}, (
        "the report must contain exactly total_requests, unique_ips, and top_path"
    )
    assert type(report["total_requests"]) is int, "total_requests must be an integer"
    assert type(report["unique_ips"]) is int, "unique_ips must be an integer"
    assert isinstance(report["top_path"], str), "top_path must be a string"


def test_criterion_3_total_requests() -> None:
    """Success criterion 3: total_requests equals the number of valid access-log
    entries."""
    entries = parse_access_log()
    report = load_report()

    assert report["total_requests"] == len(entries)


def test_criterion_4_unique_ips() -> None:
    """Success criterion 4: unique_ips equals the number of distinct client IP
    addresses among the valid entries."""
    entries = parse_access_log()
    expected = len({ip for ip, _ in entries})
    report = load_report()

    assert report["unique_ips"] == expected


def test_criterion_5_top_path() -> None:
    """Success criterion 5: top_path is the most frequently requested path among
    valid entries; if multiple paths tie, use the one that appears first in
    /app/access.log."""
    entries = parse_access_log()
    expected = expected_top_path(entries)
    report = load_report()

    assert report["top_path"] == expected
