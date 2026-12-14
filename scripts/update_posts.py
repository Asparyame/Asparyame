"""Fetch latest posts from the blog RSS feed and update README.md."""

from __future__ import annotations

import email.utils
import pathlib
import re
import urllib.request
import xml.etree.ElementTree as ET

RSS_URL = "https://asparyame.github.io/rss.xml"
README_PATH = pathlib.Path(__file__).resolve().parent.parent / "README.md"
START_MARKER = "<!-- BLOG-POST-LIST:START -->"
END_MARKER = "<!-- BLOG-POST-LIST:END -->"
MAX_POSTS = 5


def fetch_latest_posts(url: str, limit: int = MAX_POSTS) -> list[tuple[str, str, str]]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Asparyame-Profile-Sync/1.0"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        xml_bytes = resp.read()

    root = ET.fromstring(xml_bytes)
    items: list[tuple[str, str, str]] = []
    for item in root.findall("./channel/item")[:limit]:
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        pub_raw = (item.findtext("pubDate") or "").strip()
        date_str = ""
        if pub_raw:
            try:
                dt = email.utils.parsedate_to_datetime(pub_raw)
                date_str = dt.strftime("%Y-%m-%d")
            except (TypeError, ValueError):
                date_str = pub_raw[:10]
        if title and link:
            items.append((date_str, title, link))
    return items


def format_markdown(posts: list[tuple[str, str, str]]) -> str:
    lines = []
    for date_str, title, link in posts:
        safe_title = title.replace("[", r"\[").replace("]", r"\]")
        prefix = f"`{date_str}` · " if date_str else ""
        lines.append(f"- {prefix}[{safe_title}]({link})")
    return "\n".join(lines)


def update_readme(posts_md: str) -> bool:
    content = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"({re.escape(START_MARKER)})(.*?)({re.escape(END_MARKER)})",
        re.DOTALL,
    )
    replacement = f"\\1\n{posts_md}\n\\3"
    updated, count = pattern.subn(replacement, content, count=1)
    if count == 0:
        raise RuntimeError("Blog post markers not found in README.md")
    if updated == content:
        return False
    README_PATH.write_text(updated, encoding="utf-8")
    return True


def main() -> None:
    posts = fetch_latest_posts(RSS_URL)
    if not posts:
        print("No posts found in RSS feed; skipping update.")
        return
    changed = update_readme(format_markdown(posts))
    print("README.md updated." if changed else "README.md is already up to date.")


if __name__ == "__main__":
    main()
