"""Health check for the company brain wiki.

Checks:
  1. Broken links   – [[page]] links that point to no page
  2. Orphan pages   – pages nothing else links to
  3. Index coverage – pages missing from wiki/index.md
  4. Frontmatter    – pages missing title / type
  5. Source coverage – files in raw/ with no summary page in wiki/sources/

Usage:  python scripts/lint_wiki.py      (exit code 1 if any problem is found)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE_DIRS = [ROOT / "wiki", ROOT / "engagement"]
LINK = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
SKIP_ORPHAN = {"index", "log"}


def pages():
    out = {}
    for d in PAGE_DIRS:
        for p in d.rglob("*.md"):
            out[p.stem] = p
    return out


def frontmatter(text):
    if not text.startswith("---"):
        return {}
    block = text.split("---", 2)[1]
    return dict(line.split(":", 1) for line in block.strip().splitlines() if ":" in line)


def main():
    all_pages = pages()
    inbound = {name: 0 for name in all_pages}
    problems = []

    for name, path in all_pages.items():
        text = path.read_text()
        fm = frontmatter(text)
        for key in ("title", "type"):
            if name not in SKIP_ORPHAN and key not in fm:
                problems.append(f"Frontmatter: {path.relative_to(ROOT)} is missing '{key}'")
        for target in set(LINK.findall(text)):
            target = target.strip()
            if target not in all_pages:
                problems.append(f"Broken link: [[{target}]] in {path.relative_to(ROOT)}")
            elif target != name:
                inbound[target] += 1

    for name, n in inbound.items():
        if n == 0 and name not in SKIP_ORPHAN:
            problems.append(f"Orphan: {all_pages[name].relative_to(ROOT)} has no inbound links")

    index_text = (ROOT / "wiki" / "index.md").read_text()
    indexed = set(LINK.findall(index_text))
    for name, path in all_pages.items():
        if name not in SKIP_ORPHAN and name not in indexed:
            problems.append(f"Index: {path.relative_to(ROOT)} is not listed in wiki/index.md")

    for raw in (ROOT / "raw").iterdir():
        stem = raw.stem
        summary = stem if stem in all_pages else re.sub(r"-\d{4}(-\d{2})?$", "", stem)
        if summary not in all_pages:
            problems.append(f"Source: raw/{raw.name} has no summary page in wiki/sources/")

    print(f"Checked {len(all_pages)} pages and {len(list((ROOT / 'raw').iterdir()))} raw sources.")
    if problems:
        print(f"{len(problems)} problem(s) found:")
        for p in sorted(problems):
            print("  -", p)
        sys.exit(1)
    print("No problems found.")


if __name__ == "__main__":
    main()
