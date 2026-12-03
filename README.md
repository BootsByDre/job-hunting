# job-hunting

[![tests](https://github.com/BootsByDre/job-hunting/actions/workflows/test.yml/badge.svg)](https://github.com/BootsByDre/job-hunting/actions/workflows/test.yml)

A [Claude Code skill](https://docs.claude.com/en/docs/claude-code/skills) that
helps with a job search. Give it a company name, a role title, or a job-posting
URL. It sets up a folder for that employer in Google Drive, sends out parallel
research agents, and writes a sourced pre-interview brief (the **Meta** doc).

```
/job-hunt Acme Robotics
/job-hunt Staff Software Engineer at Acme Robotics
/job-hunt https://jobs.example.com/acme-robotics/staff-software-engineer
```

## What it does

1. **Works out the employer and role** from the argument. If the employer name is ambiguous, it asks which company you mean.
2. **Sets up Drive**: finds `Job Applications/`, then finds or creates `<Employer>/`.
3. **Runs three research agents in parallel**, each responsible for its own sections of the doc:
   - *Company & history*: summary, HQ, headcount, and a timeline of founding, funding, acquisitions and layoffs
   - *Market*: products, competitors, positioning
   - *Roles*: open postings that fit the candidate, plus private notes for later interview prep
4. **Assembles and checks the results**: cross-checks facts between agents, requires an inline source for every claim, and flags any gaps.
5. **Writes the Meta doc**: always a new doc, created via HTML-to-Docs conversion, with two tabs:
   - **Meta**: the short, sourced brief.
   - **Audit**: everything behind it. For each agent: the searches it ran, the sources it read, the claims it kept and dropped, and why. Plus the conflicts and cuts made during assembly, and the skill version that produced the doc.

## Layout

```
skills/job-hunt/
├── SKILL.md                    # entry point: the workflow
├── templates/
│   ├── meta.md                 # Meta tab sections and prompts (single source of truth)
│   └── audit.md                # Audit tab structure
├── references/
│   ├── research-agents.md      # parallel agent briefs, sourcing rules, audit return format
│   └── drive.md                # Drive layout, scope, and how the doc and tabs are written
├── scripts/
│   └── md_to_docs.py           # Markdown -> Google Docs API requests (positions computed in code)
└── config.example.json         # copy to config.json with your Drive folder ID
tests/
└── test_md_to_docs.py          # unit, golden and CLI tests for the script (stdlib unittest)
```

Tests live outside the skill folder so they aren't installed with it.

### Design notes

- **The template drives the agents.** Each section of `templates/meta.md` maps to exactly one agent brief. To add a section, edit both files. The section prompts in the template are the questions the agents answer.
- **Progressive disclosure.** `SKILL.md` stays short and links to the reference files, which are read only when needed.
- **Linked sections share an agent.** Products and Competitors go to the same agent so the two sections can't contradict each other. Fact-checking across agents happens at assembly time.
- **Tightly scoped Drive access.** The skill touches only the root folder, employer folders, and the Meta docs it creates. It never reads, edits, or moves anything else.
- **Auditable by design.** Each agent's output contract includes an audit block alongside its doc section, so the record of what was found and discarded is produced during the research, not reconstructed afterwards.
- **Deterministic work goes in code.** The Docs API places text by UTF-16 character position. Rather than have the model count characters, `md_to_docs.py` computes the positions and the model only writes Markdown.

## Install

```bash
git clone https://github.com/BootsByDre/job-hunting.git
ln -s "$PWD/job-hunting/skills/job-hunt" ~/.claude/skills/job-hunt
cp job-hunting/skills/job-hunt/config.example.json job-hunting/skills/job-hunt/config.json  # then add your folder ID
git -C job-hunting config core.hooksPath .githooks  # run the tests before every push
```

Requires the Google Drive and Google Docs connectors to be enabled in Claude, and `python3` (3.10+) for the helper script.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

No dependencies to install. Each test checks that a formatting range covers the intended text, by slicing the inserted text in UTF-16 units the way the Docs API does. The golden test pins output that was applied to a real Google Doc and checked by reading it back. The suite runs at three points:

- **Before any push**: the `.githooks/pre-push` hook blocks the push if a test fails (enabled by the `core.hooksPath` line above).
- **By coding agents**: [`AGENTS.md`](AGENTS.md), loaded by Claude Code through `CLAUDE.md`, tells agents to run the suite before pushing and never to bypass the hook.
- **In CI**: on Python 3.10 and 3.12, on every push.

## Roadmap

- Recruiter Questions doc
- Interview prep: likely questions, and stories mapped to the role's requirements
- Tailored resume and cover letter generation
