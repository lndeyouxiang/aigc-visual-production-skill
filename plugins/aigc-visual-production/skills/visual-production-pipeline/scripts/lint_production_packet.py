from __future__ import annotations

import argparse
import re
from pathlib import Path


VAGUE_WORDS = [
    "cinematic",
    "premium",
    "atmospheric",
    "beautiful",
    "cool",
    "high-end",
    "movie-like",
    "angry",
    "welcoming",
    "电影感",
    "高级感",
    "氛围感",
    "好看",
    "酷",
    "生气",
    "欢迎",
]

DIRECTION_PATTERN = re.compile(r"(?<!screen )\b(left|right|front|back)\b", re.IGNORECASE)
CHINESE_DIRECTION_PATTERN = re.compile(r"(?<!画面)[左右前后]")


def lint_text(text: str) -> list[str]:
    issues: list[str] = []
    lower = text.lower()

    vague_found = [word for word in VAGUE_WORDS if word.lower() in lower or word in text]
    if vague_found:
        issues.append("Vague words need visible evidence: " + ", ".join(sorted(set(vague_found))))

    if DIRECTION_PATTERN.search(text):
        issues.append("Unanchored English direction found. Prefer screen left/right, toward camera, away from camera.")

    if CHINESE_DIRECTION_PATTERN.search(text):
        issues.append("Possible unanchored Chinese direction found. Prefer 画面左侧/画面右侧/靠近镜头/远离镜头.")

    required_sections = [
        "## Lighting Design",
        "## Performance Or Action",
        "## Prompt Control",
    ]
    missing = [section for section in required_sections if section not in text]
    if missing:
        issues.append("Missing recommended sections: " + ", ".join(missing))

    if "finish state" not in lower and "Finish state" not in text and "结束" not in text:
        issues.append("Missing finish state. Add what happens after the main action.")

    if "key light" not in lower and "Key light" not in text and "主光" not in text:
        issues.append("Missing key light direction/intensity.")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint a provider-neutral AIGC visual production packet or prompt.")
    parser.add_argument("path", help="Path to a text or markdown file")
    args = parser.parse_args()

    path = Path(args.path)
    text = path.read_text(encoding="utf-8")
    issues = lint_text(text)

    if not issues:
        print("No lint issues found.")
        return 0

    for issue in issues:
        print(f"- {issue}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
