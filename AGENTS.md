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
  the fictional "Acme Robotics" for examples. Resume content is personal too:
  never commit real resume text or metrics. The Drive folder ID lives in the plugin's `userConfig` (Claude Code settings),
  not in the repo.

## Repo layout

The repo root is a Claude Code plugin (`.claude-plugin/plugin.json`) and its
own single-plugin marketplace (`.claude-plugin/marketplace.json`).

- `skills/<name>/` holds one skill each: `job-hunt` and `resume-builder`.
- `shared/` holds files several skills use: `drive.md` (Drive rules) and
  `scripts/md_to_docs.py`. Skills refer to them as
  `${CLAUDE_PLUGIN_ROOT}/shared/...`, which Claude Code substitutes when it
  loads a skill. Never use relative paths like `../../shared` in a skill:
  marketplace installs copy the plugin into a cache.
- Any code under `shared/scripts/` or `skills/*/scripts/` needs tests in
  `tests/`. If a script's output changes, check it against a real Google Doc
  and update the golden test.
- After changing either manifest, run `claude plugin validate .`.
