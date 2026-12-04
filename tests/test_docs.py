"""Checks that the decision records (ADRs) in docs/decisions/ follow the rules in ADR-0027.

Each ADR has a fixed front matter (status, date), numbers have no gaps or repeats,
and the index table in docs/decisions/README.md matches the files.
"""

import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
DECISIONS_DIR = REPO_ROOT / "docs" / "decisions"
INDEX_FILE = DECISIONS_DIR / "README.md"

ADR_FILES = sorted(DECISIONS_DIR.glob("[0-9][0-9][0-9][0-9]-*.md"))

STATUS_PATTERN = re.compile(r"accepted|deprecated|superseded by ADR-(\d{4})")
# One index row: | [0007](0007-name.md) | Title | status | YYYY-MM-DD |
INDEX_ROW_PATTERN = re.compile(
    r"^\| \[(\d{4})\]\(([^)]+)\) \| .+ \| (.+) \| (\d{4}-\d{2}-\d{2}) \|$"
)


@dataclass(frozen=True)
class FrontMatter:
    status: str
    date: str
    title: str


def read_lines(path: Path) -> list[str]:
    # splitlines() accepts LF and CRLF, so the test works on Windows checkouts and in CI.
    return path.read_text(encoding="utf-8").splitlines()


def parse_front_matter(lines: list[str]) -> FrontMatter:
    """Read the 2-line front matter fixed by template.md, and the first '# ' title line."""
    assert len(lines) >= 4, "file is too short for front matter"
    assert lines[0] == "---" and lines[3] == "---", "front matter must be 2 lines between ---"
    assert lines[1].startswith("status: "), "line 2 must be 'status: ...'"
    assert lines[2].startswith("date: "), "line 3 must be 'date: ...'"
    titles = [line for line in lines[4:] if line.startswith("# ")]
    assert titles, "no '# NNNN. Title' line"
    return FrontMatter(
        status=lines[1].removeprefix("status: "),
        date=lines[2].removeprefix("date: "),
        title=titles[0],
    )


def adr_number(path: Path) -> int:
    return int(path.name[:4])


@pytest.mark.parametrize("path", ADR_FILES, ids=lambda p: p.name)
def test_adr_front_matter(path: Path) -> None:
    front = parse_front_matter(read_lines(path))

    status = STATUS_PATTERN.fullmatch(front.status)
    assert status, f"unknown status {front.status!r}"
    if superseded_by := status.group(1):
        assert any(p.name.startswith(f"{superseded_by}-") for p in ADR_FILES), (
            f"superseded by ADR-{superseded_by}, which does not exist"
        )

    # fromisoformat also rejects dates that do not exist, such as 2026-13-01.
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", front.date), f"date {front.date!r} is not YYYY-MM-DD"
    date.fromisoformat(front.date)

    assert front.title.startswith(f"# {path.name[:4]}. "), (
        f"title {front.title!r} must start with '# {path.name[:4]}. '"
    )


def test_adr_numbers_have_no_gaps_or_repeats() -> None:
    numbers = [adr_number(p) for p in ADR_FILES]
    assert numbers == list(range(1, len(numbers) + 1)), f"ADR numbers: {numbers}"


def test_index_matches_files() -> None:
    rows = [m for line in read_lines(INDEX_FILE) if (m := INDEX_ROW_PATTERN.match(line))]
    linked = [m.group(2) for m in rows]

    assert sorted(linked) == [p.name for p in ADR_FILES], "index rows and ADR files differ"
    assert len(linked) == len(set(linked)), "an ADR is listed more than once in the index"

    for row in rows:
        number, file_name, status, row_date = row.groups()
        assert file_name.startswith(f"{number}-"), f"row [{number}] links to {file_name}"
        front = parse_front_matter(read_lines(DECISIONS_DIR / file_name))
        assert (status, row_date) == (front.status, front.date), (
            f"index row for {file_name} says {status}, {row_date}; "
            f"file says {front.status}, {front.date}"
        )
