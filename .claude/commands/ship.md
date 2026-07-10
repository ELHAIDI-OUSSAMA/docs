---
description: Validate, commit, and push the current work
---

Ship the current working-tree changes. Arguments: $ARGUMENTS (optional commit
message; write one from the diff if omitted).

1. Run `python3 scripts/check_docs.py` — must pass before anything is
   committed. Fix failures first.
2. Append the session's entry to `.claude/request-log.md` (see CLAUDE.md) if
   not already done.
3. `git add` the relevant files, commit with a clear message, and
   `git push -u origin <current branch>`.
4. Do NOT open a pull request unless explicitly asked.
