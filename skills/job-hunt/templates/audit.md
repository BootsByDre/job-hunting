# Audit template

The Audit tab is the second tab of the Meta doc. It records everything the
research produced: what was found, where it came from, what made it into the
Meta tab, what didn't, and why. Use it to check a Meta doc's claims and to debug
the skill.

It's assembled from the `### Audit` block each research agent returns (see the
shared rules in `../references/research-agents.md`), plus the orchestrator's
own assembly decisions.

The "why" entries are the agents' own explanations, written after the fact.
They're useful for spotting bad sources or rules applied wrongly, but they
aren't a record of the model's internal reasoning.

Write the tab in the restricted Markdown that `${CLAUDE_PLUGIN_ROOT}/shared/scripts/md_to_docs.py`
accepts (see that script's docstring). Structure:

---

## Run

- Date: YYYY-MM-DD
- Input: the exact argument the user gave
- Employer resolved to: name — website
- Skill version: short commit hash (append "+ uncommitted changes" if the working tree is dirty)
- Agents: Company & history, Market, Roles

## Assembly decisions

- **Conflicts:** one bullet per disagreement between agents: the claims, their sources, which one won and why.
- **Cut at assembly:** one bullet per claim the orchestrator removed (length, duplicate, couldn't verify), with the reason.
- **Gaps:** anything the Meta tab reports as unknown, and where the agents looked.

## Company & history

### Searches

- each search query run

### Sources

- [Source title](url) — used / not used — one-line reason

### Claims kept

- claim — [source](url) — source date

### Claims dropped

- claim — reason (no source, stale, wrong company, marketing language, …)

## Market

(same four subsections)

## Roles

(same four subsections, then:)

### Role notes

- Salary range, if posted
- Required vs nice-to-have skills for the named role
- Hiring team or manager, if visible
- Other roles considered and why they were left out
