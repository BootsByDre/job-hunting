# job-hunting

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
5. **Writes the Meta doc**: always a new doc, created via HTML-to-Docs conversion.

## Layout

```
skills/job-hunt/
├── SKILL.md                    # entry point: the workflow
├── templates/meta.md           # Meta doc sections and prompts (single source of truth)
├── references/
│   ├── research-agents.md      # parallel agent briefs + shared sourcing rules
│   └── drive.md                # Drive layout, scope, and how the Meta doc is written
└── config.example.json         # copy to config.json with your Drive folder ID
```

### Design notes

- **The template drives the agents.** Each section of `templates/meta.md` maps to exactly one agent brief. To add a section, edit both files. The section prompts in the template are the questions the agents answer.
- **Progressive disclosure.** `SKILL.md` stays short and links to the reference files, which are read only when needed.
- **Linked sections share an agent.** Products and Competitors go to the same agent so the two sections can't contradict each other. Fact-checking across agents happens at assembly time.
- **Tightly scoped Drive access.** The skill touches only the root folder, employer folders, and the Meta docs it creates. It never reads, edits, or moves anything else.

## Install

```bash
git clone https://github.com/BootsByDre/job-hunting.git
ln -s "$PWD/job-hunting/skills/job-hunt" ~/.claude/skills/job-hunt
cp job-hunting/skills/job-hunt/config.example.json job-hunting/skills/job-hunt/config.json  # then add your folder ID
```

Requires the Google Drive connector to be enabled in Claude.

## Roadmap

- Recruiter Questions doc
- Interview prep: likely questions, and stories mapped to the role's requirements
- Tailored resume and cover letter generation
