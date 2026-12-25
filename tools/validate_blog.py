"""Validate the blog package before publication.

Checks every article for front matter (title, date, topic), rejects
secret-shaped strings, private IP addresses, and internal markers.
Usage: python tools/validate_blog.py [root]
"""

import re
import sys
from pathlib import Path

FORBIDDEN_PATTERNS = [
    (re.compile(r"\b(?:10|172\.(?:1[6-9]|2\d|3[01])|192\.168)\.\d{1,3}\.\d{1,3}\b"), "private IP address"),
    (re.compile(r"100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}"), "tailnet-style address"),
    (re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*\S+"), "possible secret"),
    (re.compile(r"(?i)generated (by|with)|co-authored-by:"), "authorship marker"),
    (re.compile(r"\.ts\.net\b"), "internal hostname"),
]

REQUIRED_FIELDS = ("title:", "date:", "topic:")


def check_file(path: Path, errors: list) -> None:
    text = path.read_text(encoding="utf-8")
    for pattern, label in FORBIDDEN_PATTERNS:
        if pattern.search(text):
            errors.append(f"{path}: contains {label}")


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    errors = []
    articles = sorted((root / "articles").glob("*.md"))
    if not articles:
        errors.append("no articles found")
    for article in articles:
        text = article.read_text(encoding="utf-8")
        if not text.startswith("---"):
            errors.append(f"{article}: missing front matter")
        else:
            header = text.split("---", 2)[1]
            for field in REQUIRED_FIELDS:
                if field not in header:
                    errors.append(f"{article}: front matter missing {field}")
        check_file(article, errors)
    for other in root.rglob("*"):
        if other.is_file() and other.suffix in {".md", ".py"} and "articles" not in other.parts:
            if other.name == "validate_blog.py":
                continue
            check_file(other, errors)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(articles)} articles validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
