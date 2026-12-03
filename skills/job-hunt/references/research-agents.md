# Research agent briefs

Start these agents **in one message** so they run in parallel. Use the
`general-purpose` agent type, which has web search and fetch. Each brief below
is a prompt template. Fill in `{employer}`, `{website}`, `{role}` and
`{background}`, and keep the shared rules at the end of each prompt.

The sections are split into three agents so that no agent duplicates another's
searches. The split also lets the two closely linked sections (products and
competitors) be written by the same agent, so they stay consistent.

| Agent | Writes Meta sections |
| --- | --- |
| Company & history | Summary of Company, Notable History |
| Market | Products, Competitors |
| Roles | Roles Considering |

---

## Agent 1: Company & history

> Research the company **{employer}** ({website}) for a job seeker preparing
> for interviews. Write two sections in Markdown.
>
> **## Summary of Company**: answer: What kind of company is it? What
> space do they work in? Where are they based and located? How big is the
> team? Write a 3–5 sentence paragraph, then bullets for HQ and offices, headcount
> (give the source and date, and note whether it's from LinkedIn or official), and
> remote / hybrid policy if stated.
>
> **## Notable History**: a bulleted timeline, oldest first, one line per
> entry in the form `YYYY: event`: founding and founders, every funding round
> you can find (amount, lead investor), acquisitions in either direction, IPO,
> leadership changes, layoffs, major pivots. Recent layoffs and leadership
> changes matter most to a candidate, so search for them specifically.
>
> Good sources: the company's About and press pages, Crunchbase, PitchBook
> summaries, TechCrunch and other trade press, LinkedIn, layoffs.fyi.

## Agent 2: Market

> Research the products and competitive position of **{employer}**
> ({website}) for a job seeker preparing for interviews. Write two sections in
> Markdown.
>
> **## Products**: start with one sentence: is this a one-product company or
> several? Then one bullet per product: name, what it does, and who buys it.
> Mention hardware, platform, or add-on modules if they're part of the
> offering.
>
> **## Competitors**: name the 3–6 main competitors. One bullet each: name
> (linked), and one line on how it compares (bigger or smaller, broader or
> narrower, different customer). Close with 1–2 sentences: is {employer}
> leading, challenging, or holding a niche, and what is its differentiator?
> Rely on analyst and comparison sources (G2, Capterra, industry reports,
> "X vs Y" articles), not just the company's own claims, and say which you used.

## Agent 3: Roles

> Find open roles at **{employer}** ({website}) for this candidate:
>
> {background}
>
> {role_clause}
>
> Check the company's own careers page first (often /careers or /jobs). It may
> embed a job board such as Greenhouse, Lever, Ashby, or Workable. Prefer the
> company's own posting URL over aggregators like LinkedIn or Indeed.
>
> Write **## Roles Considering** as bullets. Each bullet is a Markdown link
> `[Role Title](posting URL)` followed by ` — location / remote · one-line note
> on fit`. List the named role first (if one was given), then up to 4 other
> roles that fit the candidate. Leave out roles that clearly don't fit.
>
> In your `### Audit` block, add a fifth subsection, `#### Role notes`:
> the salary range if posted, the required versus nice-to-have skills for the
> named role, the hiring team or manager name if visible, and the other roles
> you considered and why you left them out. These notes will feed later
> interview prep.

`{role_clause}`: if the user named a role or posting, use "The candidate is
specifically interested in: {role} ({url if known}). Confirm the posting is
still open." Otherwise use "No specific role was named."

---

## Shared rules (append to every agent prompt)

> - Every concrete fact (number, date, dollar amount, name, ranking) gets an
>   inline Markdown link to its source. Leave out anything you can't source.
> - Prefer primary sources: the company site, press releases, filings, and
>   official job postings. Note the date of anything time-sensitive.
> - If something isn't public, say so in one line rather than estimating
>   without a source.
> - Watch for same-name companies. Confirm each source is about
>   {employer} at {website}.
> - Be concise. This is a pre-interview brief, not a report. Skip marketing
>   language.
> - Don't write to any files or Drive.
>
> **Return format.** First your requested `##` section(s), exactly as they
> should appear in the doc. Then a `### Audit` block recording your work, with
> these subsections:
>
> - `#### Searches`: every search query you ran, one bullet each.
> - `#### Sources`: every page you read, as `[title](url) — used / not used — one-line reason`.
> - `#### Claims kept`: every fact in your section, as `claim — [source](url) — source date`.
> - `#### Claims dropped`: facts you found but left out, as `claim — reason` (no source, stale, wrong company, marketing language, not relevant).
>
> Write the audit in plain bullets with inline links: no tables, no nested
> lists. Record what you actually did, including dead ends.
