---
description: Create a new docs page and wire it into navigation
---

Create a new documentation page. Arguments: $ARGUMENTS (a path like
`guides/rate-limits` and/or a topic description).

1. Create the `.mdx` file at the given path with `title` and `description`
   frontmatter. Infer a sensible title from the path/topic. Write real draft
   content for the topic — structure with headings, a short intro, and
   Mintlify components (`<Card>`, `<Steps>`, `<CodeGroup>`) where they help.
   Match the tone of existing pages in this repo.
2. Add the page path (no extension) to `docs.json` navigation in the most
   fitting existing group; if none fits, create a new group and say so.
3. Run `python3 scripts/check_docs.py` and fix anything it reports.

If the arguments don't specify where the page belongs, pick the most
sensible location and mention the choice — don't ask.
