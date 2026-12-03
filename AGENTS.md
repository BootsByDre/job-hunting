# Agent instructions

Instructions for AI coding agents working in this repo. Claude Code loads this
file through `CLAUDE.md`.

## Before every push: run the tests

```bash
python3 -m unittest discover -s tests
```

- Run it before **every** push, whatever changed. It takes under a second.
  "Only when Python files changed" is easy to misjudge, for example after an
  edit to a test or to the Markdown format the script accepts.
- If anything fails, don't push. Fix it, or report the failure with its
  output and stop.
- The `.githooks/pre-push` hook enforces this too, but don't rely on it:
  it only runs if `core.hooksPath` is set in that clone. Run the tests yourself.
- Never bypass the hook with `git push --no-verify`.

## Committing and pushing

- Don't commit or push until the user explicitly says to. Keep changes local
  and say they're pending.
- This repo is public. Never commit real employer names, job postings, Drive
  file or folder IDs, or anything else from the user's actual job search. Use
  the fictional "Acme Robotics" for examples. `config.json` is gitignored for
  this reason.

## Repo layout

- `skills/job-hunt/` is the skill itself. It's symlinked into
  `~/.claude/skills/`, so edits take effect immediately in local sessions.
- `tests/` sits outside the skill folder on purpose, so tests aren't installed
  with the skill.
- Any code under `skills/job-hunt/scripts/` needs tests in `tests/`. If a script's
  output changes, check it against a real Google Doc and update the golden test.
