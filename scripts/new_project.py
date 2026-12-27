"""Create a new Excel-to-video project folder from the template.

Usage: python new_project.py <target-folder> --name "فیلم مجمع ۱۴۰۵" --year 1405
Never overwrites existing files.
"""
import argparse
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
STAGES = ["assets", "1-excel", "1-excel/sources", "2-deck", "3-script", "4-audio", "5-video"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--name", required=True)
    ap.add_argument("--year", required=True)
    ap.add_argument("--language", choices=("en", "fa"), default="fa",
                    help="project template language (default: fa)")
    a = ap.parse_args()
    template = ASSETS / ("project-template-en" if a.language == "en" else "project-template")
    if not (template / "PROJECT.md").is_file():
        ap.error(f"Missing template: {template}")

    root = Path(a.target)
    root.mkdir(parents=True, exist_ok=True)
    for s in STAGES:
        (root / s).mkdir(exist_ok=True)
    for src in template.glob("*.md"):
        dst = root / src.name
        if dst.exists():
            print(f"skip (exists): {dst}")
            continue
        text = src.read_text(encoding="utf-8")
        text = text.replace("{{PROJECT_NAME}}", a.name).replace("{{YEAR}}", a.year)
        dst.write_text(text, encoding="utf-8")
        print(f"created: {dst}")


if __name__ == "__main__":
    sys.exit(main())
