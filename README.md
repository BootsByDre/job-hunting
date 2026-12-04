# job-hunting

[![tests](https://github.com/BootsByDre/job-hunting/actions/workflows/test.yml/badge.svg)](https://github.com/BootsByDre/job-hunting/actions/workflows/test.yml)

A [Claude Code plugin](https://code.claude.com/docs/en/plugins) for job
searching. Its skills work in your Google Drive "Job Applications" folder.

| Skill | What it does |
|---|---|
| `/job-hunting:job-hunt` | Researches an employer with parallel agents and writes a sourced pre-interview brief (the **Meta** doc) into the employer's folder. |

```
/job-hunting:job-hunt Acme Robotics
/job-hunting:job-hunt https://jobs.example.com/acme-robotics/staff-software-engineer
```

## job-hunt

1. **Works out the employer and role** from the argument. If the employer name is ambiguous, it asks which company you mean.
2. **Sets up Drive**: finds `Job Applications/`, then finds or creates `<Employer>/`.
3. **Runs three research agents in parallel**, each responsible for its own sections of the doc:
   - *Company & history*: summary, HQ, headcount, and a timeline of founding, funding, acquisitions and layoffs
   - *Market*: products, competitors, positioning
   - *Roles*: open postings that fit the candidate, plus private notes for later interview prep
4. **Assembles and checks the results**: cross-checks facts between agents, requires an inline source for every claim, and flags any gaps.
5. **Writes the Meta doc**: always a new doc, created via HTML-to-Docs conversion, with two tabs:
   - **Meta**: the short, sourced brief.
   - **Audit**: everything behind it. For each agent: the searches it ran, the sources it read, the claims it kept and dropped, and why. Plus the conflicts and cuts made during assembly, and the plugin version that produced the doc.

## Layout

```
.claude-plugin/
├── plugin.json                 # plugin manifest (name, version, userConfig for the Drive folder ID)
└── marketplace.json            # lets this repo be added as a single-plugin marketplace
shared/
├── drive.md                    # Drive rules every skill follows: root folder, employer folders, writing docs, scope
└── scripts/
    └── md_to_docs.py           # Markdown -> Google Docs API requests (positions computed in code)
skills/
└── job-hunt/
    ├── SKILL.md                # entry point: the workflow
    ├── templates/
    │   ├── meta.md             # Meta tab sections and prompts (single source of truth)
    │   └── audit.md            # Audit tab structure
    └── references/
        ├── research-agents.md  # parallel agent briefs, sourcing rules, audit return format
        └── drive.md            # job-hunt's Drive layout, Meta doc and Audit tab
tests/
└── test_md_to_docs.py          # unit, golden and CLI tests for the script (stdlib unittest)
```

### Design notes

- **One plugin, room for several skills.** Each skill has its own trigger description, so each kind of request goes to the right place. Shared code and Drive rules sit in `shared/` and are referenced as `${CLAUDE_PLUGIN_ROOT}/shared/...`, never by relative path, because marketplace installs copy the plugin into a cache.
- **The template drives the agents.** Each section of `templates/meta.md` maps to exactly one agent brief. To add a section, edit both files. The section prompts in the template are the questions the agents answer.
- **Progressive disclosure.** Each `SKILL.md` stays short and links to the reference files, which are read only when needed.
- **Linked sections share an agent.** Products and Competitors go to the same agent so the two sections can't contradict each other. Fact-checking across agents happens at assembly time.
- **Tightly scoped Drive access.** Each skill names exactly what it may touch. It never reads, edits, or moves anything else.
- **Auditable by design.** Each agent's output contract includes an audit block alongside its doc section, so the record of what was found and discarded is produced during the research, not reconstructed afterwards.
- **Deterministic work goes in code.** The Docs API places text by UTF-16 character position. Rather than have the model count characters, `md_to_docs.py` computes the positions and the model only writes Markdown.
- **No personal data in the repo.** The Drive folder ID is a plugin setting, not a file.

## Install

From GitHub, inside a Claude Code session:

```
/plugin marketplace add BootsByDre/job-hunting
/plugin install job-hunting@job-hunting
```

For development, add your clone as a local marketplace. The plugin then loads
in place, so edits apply on `/reload-plugins` or in the next session:

```bash
git clone https://github.com/BootsByDre/job-hunting.git
```

```bash
claude plugin marketplace add ./job-hunting
```

```bash
claude plugin install job-hunting@job-hunting
```

```bash
git -C job-hunting config core.hooksPath .githooks  # run the tests before every push
```

Then set your Drive folder ID with `/plugin configure job-hunting`. If you
skip this, the skills search Drive for a folder named "Job Applications".

Requires Claude Code 2.1.275 or later, the Google Drive and Google Docs
connectors enabled in Claude, and `python3` (3.10+) for the helper script.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

No dependencies to install. Each test checks that a formatting range covers the intended text, by slicing the inserted text in UTF-16 units the way the Docs API does. The golden test pins output that was applied to a real Google Doc and checked by reading it back. The suite runs at three points:

- **Before any push**: the `.githooks/pre-push` hook blocks the push if a test fails (enabled by the `core.hooksPath` line above).
- **By coding agents**: [`AGENTS.md`](AGENTS.md), loaded by Claude Code through `CLAUDE.md`, tells agents to run the suite before pushing and never to bypass the hook.
- **In CI**: on Python 3.10 and 3.12, on every push.

## Roadmap

- Resume builder: a parse-safe template, a master resume, and copies tailored to one posting
- Recruiter Questions doc
- Interview prep: likely questions, and stories mapped to the role's requirements
- Cover letter generation
