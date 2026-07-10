---
description: Validate navigation, links, images, and frontmatter; fix findings
---

Run `python3 scripts/check_docs.py`.

- If it exits clean, say so — done.
- For each finding, fix it: add missing pages to `docs.json` navigation (or
  delete truly orphaned files only if they are clearly dead — ask via commit
  message note, don't silently drop content), repair broken internal links,
  add missing frontmatter, remove references to missing images.
- Re-run until clean, then summarize what was fixed.
