# Resume guidelines

The rules this skill follows when building a main resume or a resume tailored
to one posting. Facts about the user are not rules: they come from the user's
sources (section 3).

---

## 1. Five non-negotiables

1. **Facts from the sources, edits carried over.** Every fact comes from the user's sources (section 3). The latest main resume isn't a source, but the edits made to it carry over to the next one, so iteration isn't lost. A fact found only in that resume is checked with the user first, so a mistake can't spread from one version to the next.
2. **Parse-safe.** Single column, standard headings, plain text. Boring formatting reads more accurately for both software and people.
3. **Evidence-based.** Every line traces back to a fact in the sources.
4. **Truth-checked.** No invented numbers, tools, titles or keywords. If it can't be backed up in an interview, it doesn't go on the page.
5. **In the user's voice.** Details only the user would write. No generic buzzwords or filler.

## 2. How a resume is actually read

Myths to ignore:

- ATS auto-rejection is mostly a myth. Software rarely makes the reject call.
- Recruiters spend more than 6 seconds.
- Using AI isn't an automatic rejection, but unpersonalized AI output is. Many hiring managers see AI use as a good sign; what they reject is an AI-heavy resume that shows little effort.
- It doesn't need to be one page (see section 5).

The pipeline, and what each stage means for the resume:

| Stage | What happens | What the resume must do |
|---|---|---|
| **Parse** | Software pulls fields out of the file | Simple layout, standard headings, selectable text |
| **Knockout** | Filters on work authorization, location, licenses | Make these facts easy to find; LinkedIn URL near the top |
| **Search** | Recruiters query the pool for what the hiring manager asked for | Use the posting's own words for work actually done |
| **Skim** | A human reads it | Clear fit, quantified results, context on each employer |

Put simply, the resume has to **pass the software** (be easy to process and
show the match, which gets it in the door) and then **pass the human** (which
gets the user moved forward). Optimize for parsing and search, not for an
imaginary auto-rejector.

## 3. Sources and the main resume

**The sources** are the only place facts come from:

- the user's **work-history doc**: freeform notes they keep, with the raw facts behind each role;
- the user's **LinkedIn profile**, exported as a PDF;
- the user's **own resume**, one they made before using this skill (first run only; see below);
- what the user tells you **in the current run**.

A resume needs at least one of the first three. Any one is enough on its own.

**The user's own resume bootstraps the first run.** Until this skill has
written a main resume, ask for the user's existing resume. It's optional.
Once a `Current - Main Resume` exists, don't ask for it again: the latest main
resume takes its place. So nothing is lost, offer to hand back to the
work-history doc any fact that only the user's own resume had.

**The latest main resume carries over, but isn't a source.** The user may
have edited it after it was written, or refined it over several runs. Read
the newest `Current - Main Resume` and compare it with what the sources alone
would produce:

- **Wording, order and cuts** that differ carry over, as long as every fact still traces to a source. List each one under the draft.
- **A fact found only in that resume** is never used silently. Ask the user whether it's true. If it is, it becomes a fact from this run: use it, and hand it back to the work-history doc. If not, leave it out.
- **A line that conflicts with the sources** (a date, a number, a title): ask which is right.

Older versions are never read.

- **Know where every number comes from.** If a source doesn't say, ask.
- **Hand new facts back.** Facts learned in conversation exist only for this run. After each role, offer to append them to the work-history doc, so the next run has them. Append the user's raw facts, never polished resume text: a resume line written into a source would later be read back as fact. Never change anything already in the doc.
- Gather each role's facts as three things: **the final result, what the user personally contributed, and how they did it.** Capture facts first; polish later.

**The main resume** is one role-agnostic resume, for job boards and general
applications. Its headline can name more than one role when they're
neighbors (for example team lead and senior engineer). Roles far apart are a
job for tailoring.

- **Add one line per employer on what the company does.** A job title alone tells the reader little.
- **Show acquisitions plainly.** When the user stayed on through an acquisition, write the company once, as `Acme Robotics (acquired by Globex, 2022)`, with every title stacked under it. Listed as two separate jobs, it can read as job-hopping.
- **Translate internal jargon.** Internal tool, team and project names mean nothing outside the company. Say what the thing does.

**Field files** add the norms of a profession. Pick one from the user's
target roles: `fields/<field>.md`, such as `fields/software.md`. If no file
fits, use these guidelines alone.

## 4. Anatomy

What each section holds, and how it changes when a resume is tailored:

| Section | When tailored | Contents and rules |
|---|---|---|
| **Contact header** | Fixed | Name, city/state, email, phone, LinkedIn URL. Add the user's location preference (for example "Open to remote"), because location is a knockout filter. LinkedIn near the top helps the knockout stage. Add a GitHub or portfolio link only if it shows real, current work. |
| **Headline + summary** | Rewritten | 2-3 lines. On the main resume, they cover the user's target roles. On a tailored copy, they're written for the posting. |
| **Experience** | Selected | Choose and order the bullets that match the posting. Goes **above education** unless the user is a recent graduate; hiring managers value relevant experience over formal education. |
| **Skills** | Selected | Choose the skills the target roles or posting care about. Group them; the field file names the groups. Write out each acronym once, as in "Amazon Web Services (AWS)". List only what the user used hands-on and would be happy to be quizzed on. A tool their team used while they managed it belongs in a bullet, where they can speak to it, not in Skills. Drop dated or basic skills (office software, long-retired frameworks) unless a posting asks for them. |
| **Education / certs** | Light edit | Leave GPA off unless the user graduated in the last 3 years or the posting asks for it. |
| **Projects** | Selected | Use it to show skills the work history doesn't yet prove, especially AI (section 8). Link to inspectable proof such as GitHub. |
| **Optional** (awards, publications, volunteering) | Selected | Include one only if it shows something the target roles need, or the posting asks for it. |

## 5. Format and length

- **One column, conventional headings**: Summary, Experience, Skills, Education (plus Projects when used). The exact layout is in `../templates/resume.md`.
- **No skill bars, graphics, or multi-column templates.** Software reads simple text resumes more accurately than visual ones. AI resume tools have also made fancy visual resumes common, so they read as noise, and readers see the same templates over and over.
- **Length**: 1 page for under 5 years of experience. Otherwise 2 pages, and never more than 2.5.
- **Bold only for structure**: the name, the section headings, each company and title line (up to the ` | `), the summary's headline, and each skill group's label. Never a word or phrase inside a sentence or bullet.
- **No italics.** Google Docs' PDF export drops the spaces from italic text, so a parser reads it as run-together words.
- **Color and rules are fine** when they only mark structure: one accent color for the name and headings, a thin rule under each heading, muted gray for dates. One font throughout. `../templates/resume.md` applies all of this.
- **No dense paragraphs.** Bullets, with white space between them.
- **Follow the norms of the country the job is in.** The US norms are in `locales/us.md`, and they're the default. For another country, use `locales/<country>.md` if it exists. If it doesn't, ask the user for that country's norms, and follow them wherever they differ from the US.

## 6. Writing bullets

Every bullet is **Verb + Content + Result**: an action verb, what the user did
and its scope (team, system, budget), and the outcome.

- Example: "Led a team of 5 to rebuild the reporting pipeline, cutting page load from 8s to 2s."

Rules:

- **Quantify impact.** Quantified results get more interviews than a list of responsibilities.
- **Results, not duties.**
  - Bad: "Responsible for planning social media campaigns"
  - Good: "Drove a 30% year-over-year increase in short-form views within 2 months"
- **Metrics are more than revenue**: time saved, speed, scale, accuracy, error rate, team size. The field file lists the metrics that profession uses.
- To find metrics, ask the user clarifying questions for each experience rather than guessing.
- **When rewriting a bullet, never add or change a fact or number.**
- **Name the user's own actions.** Don't hide behind "we".
- **Credit the builder.** A lead or manager gets credit for what they did (led, coached, got approved, had the team build), never for work a report did. Ask who built it when the sources don't say.
  - Wrong: "Built the inventory forecasting service." (a report built it)
  - Right: "Coached a direct report through building the inventory forecasting service, and got it prioritized."
- **Don't inflate scope.** Say how many teams the user led, separately from the teams they worked across. Cross-team work isn't managing those teams.

## 7. Tailoring to a posting

**Tailor, but map; don't stuff.** Tailored resumes get more interviews, but
past a point, piling on keywords makes a resume perform worse.

- **Keyword mapping** (good): use the posting's words to describe work the user actually did.
- **Keyword stuffing** (bad): cram in every phrase from the posting whether or not the experience backs it up.

  - Stuffed: "Delivered customer support, customer service, and customer-focused communication to improve the customer experience"
  - Mapped: "Reduced customer complaints by 31% using AI to create an onboarding email sequence from help center documents"

The workflow, in order:

1. **Decode the posting.** Extract the must-haves, the nice-to-haves, the problems the employer needs solved, and the posting's own wording.
2. **Map evidence.** Match each requirement to proof in the sources.
3. **List gaps. Never invent.** Show the user what the sources can't support.
4. **Only then suggest bullets**, using the posting's vocabulary where it honestly fits.
5. **The user reviews every suggestion** and keeps only what they can prove. A keyword with no real experience behind it is removed.
6. **Rewrite the headline and summary** for this posting.
7. **Voice pass** (section 9).

### Guardrail prompt

Every tailoring run follows these four rules:

1. Align the resume to the posting.
2. Use only facts from the sources. Don't invent.
3. List the gaps.
4. Keep the user's wording.

## 8. Proving AI skills

Hiring managers want candidates to *prove* AI skills, not just list them.

- **Proof, not a tool name.** Don't list "ChatGPT" as a skill. Write "Automated the weekly customer report with AI."
- Favor role-relevant AI skills (AI-assisted reporting, AI data cleanup) over general ones.
- Proof hiring managers accept: applying it in an interview or task, work examples or outcomes, and certifications or courses.
- **Where it's true, make the first bullet under each role an AI-related result.** Example: "Cut weekly customer-feedback reporting from 2 hours to 30 minutes by using Claude Code to build a shared database of recurring issues." When building a resume, ask about AI results for every role in the last 5 years, so none is missed. Lead with one only where a true, relevant result exists. Never force one.
- **No work example yet?** Do a small project, list it under Projects, and link to it (GitHub or a portfolio) so it's easy to inspect.

## 9. Using AI on a resume, and the voice pass

AI helps with spelling, grammar and wording. It hurts when the pitch reads
like everyone else's, because then readers can't tell who is actually
qualified.

- **Thoughtful prompt**: "Tighten this bullet using only these facts."
- **Lazy prompt**: "Make my resume better", which produces lines like "Results-driven professional with a proven track record of success."

Tightening is allowed: grammar, concision, and the posting's vocabulary for
real work. The user's phrasing and specific details stay, and facts never
change. When unsure, show the user both versions.

**Voice pass.** Before any resume is finished, remove:

- em dashes
- bolded words or phrases inside sentences
- generic buzzwords and filler ("results-driven", "proven track record", "dynamic", "passionate")
- any line the user wouldn't say out loud

Keep:

- specific details only the user would know

## 10. Changing fields

Applies only when the target role is in a different field from the work
history.

- **Hybrid format**: skills and proof up top, dated history below. Many recruiters distrust skills-only resumes.
- **Vocabulary map**: match the user's work to the words used in 5-10 target postings.
- **Bridge proof**: courses, projects and volunteering that show the move has already started.
- **Translate, don't exaggerate.** Examples from teaching: lesson planning becomes curriculum design; parent conferences become stakeholder communication; classroom management becomes facilitated group leadership.

## 11. Before sending

- [ ] Every claim traces back to the sources
- [ ] No invented numbers, tools or titles
- [ ] Voice pass done (section 9)
- [ ] Parse check passed, and one person has read it
- [ ] Title, dates and headline are consistent with LinkedIn
