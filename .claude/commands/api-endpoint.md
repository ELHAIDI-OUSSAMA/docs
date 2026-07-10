---
description: Document an API endpoint under api-reference
---

Document an API endpoint. Arguments: $ARGUMENTS (e.g. `GET /v2/hotels` plus
any notes about params/response).

1. Create `api-reference/endpoint/<name>.mdx` following the structure of the
   existing pages in `api-reference/endpoint/` (frontmatter with `title` and
   the OpenAPI-style route, request/response examples, parameter tables).
2. If an OpenAPI spec exists in the repo, reference the operation from it
   instead of hand-writing schemas; otherwise write the schemas from the
   arguments and mark anything you had to guess with a TODO comment.
3. Add the page to the "Endpoint examples" (or closest) group in `docs.json`.
4. Run `python3 scripts/check_docs.py` and fix anything it reports.
