#!/usr/bin/env python3
"""Validate the Mintlify docs tree: navigation, frontmatter, links, images.

Checks:
  1. Every page listed in docs.json navigation has a matching .mdx file.
  2. Every .mdx file (outside /snippets) is reachable from navigation.
  3. Every .mdx file has `title` and `description` frontmatter.
  4. Internal links (root-relative, no extension) resolve to a page.
  5. Referenced local images/assets exist.

Exit code 0 = clean, 1 = problems found.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def nav_pages(node):
    """Recursively collect page path strings from any docs.json navigation node."""
    pages = []
    if isinstance(node, str):
        pages.append(node)
    elif isinstance(node, list):
        for item in node:
            pages.extend(nav_pages(item))
    elif isinstance(node, dict):
        for key in ("pages", "groups", "tabs", "anchors", "navigation", "dropdowns", "versions", "languages"):
            if key in node:
                pages.extend(nav_pages(node[key]))
    return pages


def frontmatter(text):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^(\w[\w-]*):\s*(.*)$", line)
        if kv:
            fields[kv.group(1)] = kv.group(2).strip().strip("\"'")
    return fields


def strip_code(text):
    """Remove fenced code blocks and inline code spans (examples, not links)."""
    text = re.sub(r"^(`{3,}|~{3,}).*?^\1\s*$", "", text, flags=re.DOTALL | re.MULTILINE)
    return re.sub(r"`[^`\n]*`", "", text)


def internal_targets(text):
    """Root-relative link/image targets from markdown and JSX attributes."""
    text = strip_code(text)
    targets = []
    for m in re.finditer(r"\[[^\]]*\]\((/[^)\s#?]*)", text):
        targets.append(m.group(1))
    for m in re.finditer(r"(?:href|src)\s*=\s*[\"{']+\s*\"?(/[^\"}'\s#?]+)", text):
        targets.append(m.group(1))
    return targets


def main():
    problems = []
    docs_json = json.loads((ROOT / "docs.json").read_text())
    listed = nav_pages(docs_json.get("navigation", {}))
    listed_set = set(listed)

    # 1. Nav entries must exist on disk.
    for page in listed:
        if not (ROOT / f"{page}.mdx").is_file() and not (ROOT / f"{page}.md").is_file():
            problems.append(f"nav: '{page}' listed in docs.json but {page}.mdx not found")

    # 2. Pages on disk must be in nav (snippets are includes, not pages).
    for mdx in sorted(ROOT.rglob("*.mdx")):
        rel = mdx.relative_to(ROOT).with_suffix("")
        rel_str = str(rel)
        if rel_str.startswith(("snippets/", ".")) or "node_modules" in rel_str:
            continue
        if rel_str not in listed_set:
            problems.append(f"orphan: {rel_str}.mdx exists but is not in docs.json navigation")

    # 3-5. Frontmatter, links, assets.
    asset_exts = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".mp4", ".pdf", ".ico")
    for mdx in sorted(ROOT.rglob("*.mdx")):
        rel_str = str(mdx.relative_to(ROOT))
        if rel_str.startswith(".") or "node_modules" in rel_str:
            continue
        text = mdx.read_text()
        fm = frontmatter(text)
        if not rel_str.startswith("snippets/"):
            if fm is None:
                problems.append(f"frontmatter: {rel_str} has no frontmatter block")
            else:
                if not fm.get("title"):
                    problems.append(f"frontmatter: {rel_str} missing 'title'")
                # OpenAPI-backed pages take their description from the spec.
                if not fm.get("description") and not fm.get("openapi"):
                    problems.append(f"frontmatter: {rel_str} missing 'description'")
        for target in internal_targets(text):
            if target.lower().endswith(asset_exts):
                if not (ROOT / target.lstrip("/")).is_file():
                    problems.append(f"asset: {rel_str} references missing file {target}")
            else:
                page = target.rstrip("/")
                if page and page.lstrip("/") not in listed_set and not (ROOT / f"{page.lstrip('/')}.mdx").is_file():
                    problems.append(f"link: {rel_str} links to '{target}' which is not a known page")

    if problems:
        print(f"check_docs: {len(problems)} problem(s)\n")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("check_docs: clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
