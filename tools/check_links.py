"""Offline check for inline Markdown links and simple unique heading fragments."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def valid(page, href):
    url = urlsplit(href)
    if url.scheme or url.netloc:
        return url.scheme == "https" and bool(url.hostname)
    dest = (page.parent / unquote(url.path)).resolve() if url.path else page
    if not dest.is_relative_to(ROOT) or not dest.is_file():
        return False
    if not url.fragment:
        return True
    if dest.suffix != ".md":
        return False
    headings = re.findall(r"^#{1,6} +(.+)$", dest.read_text(encoding="utf-8"), re.M)
    return unquote(url.fragment) in {
        re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") for title in headings
    }


if __name__ == "__main__":
    errors = []
    count = 0
    for page in ROOT.rglob("*.md"):
        if ".git" in page.parts:
            continue
        for target in re.findall(r"\]\(([^)]*)\)", page.read_text(encoding="utf-8")):
            count += 1
            if not target or not valid(page, target):
                errors.append(f"{page.relative_to(ROOT)} -> {target}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"{count} inline targets checked (external URLs: HTTPS syntax only)")
