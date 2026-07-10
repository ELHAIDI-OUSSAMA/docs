# CLAUDE.md

Mintlify documentation site (docs.json + MDX pages). Preview locally with
`npx mint dev`; there is no build step or test suite — `python3 scripts/check_docs.py`
is the closest thing to CI and must pass before pushing.

## Repo conventions

- Every page is an `.mdx` file with `title` and `description` frontmatter.
- A page does not exist until its path (without extension) is listed in
  `docs.json` under `navigation`. When you add, move, or delete a page,
  update `docs.json` in the same commit.
- Internal links are root-relative without extension (`/essentials/settings`).
- Images live in `/images`, reusable content in `/snippets`.

## Request log (mandatory)

At the end of every session that did real work, append one line to
`.claude/request-log.md` and include it in the final commit:

    | YYYY-MM-DD | <what was asked, one line> | <outcome: pushed / answered / blocked> |

This log exists so recurring requests can be detected and turned into slash
commands. If you notice the same kind of ask three or more times in the log,
proactively create a command for it in `.claude/commands/` and mention it to
the user.

## Available commands

- `/new-page <path> <topic>` — create a page and wire it into navigation
- `/api-endpoint <method> <path>` — document an API endpoint
- `/check-docs` — validate nav, links, images, frontmatter; fix what's found
- `/ship [message]` — validate, commit, push (no PR unless asked)
