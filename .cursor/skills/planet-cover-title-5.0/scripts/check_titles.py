#!/usr/bin/env python3
"""Validate Planet Cover Title 5.0 (planet-cover-title-5.0) markdown outputs."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


if hasattr(sys.stdout, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")


TITLE_RE = re.compile(r"^\s*(?:T)?(?P<num>\d{1,2})[.、)\-：:\s]+(?P<title>.+?)\s*$")
GROUP_RE = re.compile(r"\bG(?P<num>\d{1,2})\b")
TI_RE = re.compile(r"\bT(?P<num>\d{1,2})\b")
CREATIVE_FIELDS = (
    "组号",
    "标题",
    "创意变体",
    "创意变体名",
    "最终标题",
    "高亮片段",
    "主体",
    "构图",
    "景别",
    "光线",
    "情绪",
    "视觉锤",
    "画面形式",
    "推荐优先级",
    "角度脚注",
    "行类型脚注",
)
SCORING_FIELDS = ("组号", "八维分", "综合分", "淘汰")


def count_title_chars(title: str) -> int:
    """Count visible title characters; each Unicode code point counts as one."""
    return len("".join(title.split()))


def iter_titles(text: str):
    for line_no, line in enumerate(text.splitlines(), start=1):
        match = TITLE_RE.match(line)
        if not match:
            continue
        title = match.group("title").strip()
        if title:
            yield line_no, match.group("num"), title


def split_markdown_row(line: str) -> list[str]:
    stripped = line.strip()
    if not stripped.startswith("|") or not stripped.endswith("|"):
        return []
    cells = [cell.strip() for cell in stripped.strip("|").split("|")]
    return cells


def is_separator_row(cells: list[str]) -> bool:
    return bool(cells) and all(set(cell) <= {"-", ":", " "} for cell in cells)


def iter_tables(text: str):
    current: list[tuple[int, list[str]]] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        row = split_markdown_row(line)
        if is_separator_row(row):
            continue
        if row:
            current.append((line_no, row))
            continue
        if current:
            yield current
            current = []
    if current:
        yield current


def normalize_header(cell: str) -> str:
    return re.sub(r"[\s*`【】()\[\]（）]", "", cell)


def find_table(text: str, required_headers: tuple[str, ...]):
    for table in iter_tables(text):
        header = [normalize_header(cell) for cell in table[0][1]]
        if all(any(required in cell for cell in header) for required in required_headers):
            return table
    return None


def validate_titles(text: str, limit: int, expected: int) -> list[str]:
    errors: list[str] = []
    rows = list(iter_titles(text))

    if len(rows) != expected:
        errors.append(f"Expected {expected} titles, found {len(rows)}.")

    seen_nums: set[int] = set()
    for line_no, num, title in rows:
        title_num = int(num)
        if title_num in seen_nums:
            errors.append(f"Line {line_no}: duplicate T{title_num}.")
        seen_nums.add(title_num)

        length = count_title_chars(title)
        if length > limit:
            errors.append(
                f"Line {line_no} T{num}: {length}>{limit} chars: {title}"
            )

    missing = [idx for idx in range(1, expected + 1) if idx not in seen_nums]
    if missing:
        errors.append(f"Missing title numbers: {format_ranges(missing)}.")
    return errors


def format_ranges(numbers: list[int]) -> str:
    if not numbers:
        return ""
    ranges: list[str] = []
    start = prev = numbers[0]
    for number in numbers[1:]:
        if number == prev + 1:
            prev = number
            continue
        ranges.append(f"{start}" if start == prev else f"{start}-{prev}")
        start = prev = number
    ranges.append(f"{start}" if start == prev else f"{start}-{prev}")
    return ", ".join(ranges)


def validate_creative_table(text: str, expected: int) -> list[str]:
    errors: list[str] = []
    table = find_table(text, ("组号", "画面形式"))
    if not table:
        return ["Creative table not found (requires 组号 and 画面形式 headers)."]

    header = [normalize_header(cell) for cell in table[0][1]]
    rows = table[1:]
    missing_fields = [
        field for field in CREATIVE_FIELDS if not any(field in cell for cell in header)
    ]
    if missing_fields:
        errors.append(f"Creative table missing fields: {', '.join(missing_fields)}.")

    if len(rows) != expected:
        errors.append(f"Expected {expected} creative rows, found {len(rows)}.")

    group_nums: set[int] = set()
    title_nums: set[int] = set()
    for line_no, cells in rows:
        joined = "｜".join(cells)
        group_match = GROUP_RE.search(joined)
        title_match = TI_RE.search(joined)
        if group_match:
            group_nums.add(int(group_match.group("num")))
        else:
            errors.append(f"Line {line_no}: missing group id like G12.")
        if title_match:
            title_nums.add(int(title_match.group("num")))
        else:
            errors.append(f"Line {line_no}: missing title id like T12.")

    missing_groups = [idx for idx in range(1, expected + 1) if idx not in group_nums]
    missing_titles = [idx for idx in range(1, expected + 1) if idx not in title_nums]
    if missing_groups:
        errors.append(f"Missing creative groups: G{format_ranges(missing_groups)}.")
    if missing_titles:
        errors.append(f"Missing creative title ids: T{format_ranges(missing_titles)}.")
    return errors


def validate_scoring_table(text: str, expected_top: int) -> list[str]:
    errors: list[str] = []
    table = find_table(text, ("组号", "综合分"))
    if not table:
        return ["Scoring table not found (requires 组号 and 综合分 headers)."]

    header = [normalize_header(cell) for cell in table[0][1]]
    missing_fields = [
        field for field in SCORING_FIELDS if not any(field in cell for cell in header)
    ]
    if missing_fields:
        errors.append(f"Scoring table missing fields: {', '.join(missing_fields)}.")

    top_refs = re.findall(r"\bG\d{1,2}\b", text)
    unique_refs = sorted(set(top_refs), key=lambda value: int(value[1:]))
    if len(unique_refs) < expected_top:
        errors.append(
            f"Expected at least {expected_top} referenced Top groups, found {len(unique_refs)}."
        )
    return errors


def detect_mode(text: str) -> str:
    if find_table(text, ("组号", "综合分")):
        return "scoring"
    if find_table(text, ("组号", "画面形式")):
        return "creative"
    return "titles"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate Planet Cover Title 5.0 markdown outputs."
    )
    parser.add_argument("file", nargs="?", help="Markdown/text file; stdin if omitted")
    parser.add_argument(
        "--mode",
        choices=("auto", "titles", "creative", "scoring"),
        default="titles",
        help="validation mode",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="max title length (chars); 5.0 default: <=20 (overflow <=2 titles up to 29 allowed)",
    )
    parser.add_argument("--expected", type=int, default=50, help="expected title count")
    parser.add_argument("--top", type=int, default=20, help="expected Top group count")
    args = parser.parse_args()

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()

    mode = detect_mode(text) if args.mode == "auto" else args.mode
    validators = {
        "titles": lambda: validate_titles(text, args.limit, args.expected),
        "creative": lambda: validate_creative_table(text, args.expected),
        "scoring": lambda: validate_scoring_table(text, args.top),
    }
    errors = validators[mode]()

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"OK: {mode} validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
