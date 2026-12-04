# Workflow: main-resume

Build the user's main resume, the role-agnostic one, fresh from their sources.
Follow sections 3, 6 and 8 of the guidelines.

## 1. Gather the sources

Read the sources. Then read the latest main resume, the `Current - Main
Resume` doc in `Resume/`, if there is one. It isn't a source: it's read so
its edits carry over (guidelines, section 3). Never read older versions.

Use whichever of these the user has. Any one is enough, and more is better.

1. **Work-history doc.** The link set in the plugin's settings is:
   `${user_config.work_history_doc}`
   If that's empty, or the user gives a different link, use theirs. Read it with the Google Docs connector.
2. **LinkedIn PDF.** Use the path the user gives. If they give none, look in their Downloads folder for the newest `Profile*.pdf`. Either way, before reading it, show its name and date and ask: "Have you changed your LinkedIn since then? If so, save a fresh copy (**Resources > Save to PDF**) and I'll use that." If the PDF is older than the latest `Current - Main Resume`, say so plainly: their profile may have changed since the last run, and an old export would leave those changes out. If they say nothing changed, use the copy they have.
3. **The user's own resume**, only if there's no `Current - Main Resume` yet. Ask for it: a Google Doc link, or the path to a PDF or Word file. It's optional; if they don't have one or would rather not use it, go on without it. Once a main resume exists, never ask for it.

If you find none of these, stop and ask for one:

- the link to a work-history doc, which they can save with `/plugin configure job-hunting` so it's found every time;
- a LinkedIn export: on their LinkedIn profile, **Resources > Save to PDF**; or
- their existing resume, on a first run.

If the setting is empty and the user gives a doc link, suggest they save it
with `/plugin configure job-hunting`.

## 2. Extract

From the sources, pull out:

- **Contact**: name, city and state, location preference (such as "Open to remote"), email, phone, LinkedIn URL, and a GitHub or portfolio link if there is one. Take them from the latest 's header when one exists, so the user is asked only once; it holds any change they made since. Ask only for what's missing. A LinkedIn export usually has no phone number. Don't store contact details anywhere else.
- **Target roles**: from the LinkedIn headline and About section, or the work-history doc. Confirm them with the user. Then pick the field file that fits them (guidelines, section 3) and read it.
- **Country**: where the jobs are, which picks the locale file. Assume the US unless the sources say otherwise.
- **Each role**: title, company, location, dates, and what the user did.
- **Skills, education, certifications, projects.**

Where the sources disagree (a date, a title), ask which is right. Don't pick
one silently.

## 3. Fill the gaps

Go role by role, newest first. Ask in one batch per role, and only about what
the sources don't answer:

- what the company does, in one line;
- the results, and the number behind each one, with where it comes from;
- AI results, for roles in the last 5 years;
- the "Questions to ask per role" in the field file, if there is one;
- any fact the latest main resume has for this role that the sources don't (guidelines, section 3);
- for lead roles, who built each thing: the user, or a report they led (guidelines, section 6).

Never fill a gap with a guess. A result with no number stays unquantified.

Public facts about a company (its size, funding stage, acquisition date) may be
looked up on the web when the user doesn't know them. Show what you found with
its sources, and mark them as public facts when they're handed back.

**After each role, hand its new facts back.** Once a role's answers are in,
offer to append them to the work-history doc, as "Appending facts" below
describes. Doing it role by role means a long run can't lose the user's
answers. If the user declines, keep the facts for step 6.

## 4. Draft

Build the resume from `../templates/resume.md`:

1. The headline and summary cover the confirmed target roles.
2. Write each bullet as Verb + Content + Result (guidelines, section 6). Lead each recent role with an AI result where a true one exists.
3. Keep to the length rule. Cut the weakest bullets first, never a whole recent role.
4. Carry over the latest main resume's edits (guidelines, section 3).
5. Run the voice pass.

Show the draft in chat. Under it, show a table that names the source of every
bullet: the work-history doc, LinkedIn, your own resume, or "you, in this
conversation". Then
list each edit carried over from the latest main resume. Revise until the user
approves.

## 5. Write

1. Create `Current - Main Resume YYYY-MM-DD` in `Resume/`, per `../references/drive.md`.
2. Style it, per "Styling" in `../templates/resume.md`.
3. Drop the `Current - ` prefix from the previous main resume.
4. Spot-check the new doc with `read_doc`.

## 6. Hand back

1. **New facts.** Offer to append any facts from this conversation that weren't handed back in step 3, and any fact only the user's own resume had, as "Appending facts" below describes. If there's no work-history doc, list them all and suggest the user start one with them.
2. **Feedback on the sources.** Briefly list what would make the sources stronger: missing numbers, internal jargon, or dates that disagree with LinkedIn. Only suggest. Never edit LinkedIn.
3. **Next steps.** Link the new doc, and offer to run the review workflow on it.

## Appending facts

Facts handed back to the work-history doc are raw facts in the user's own
words, grouped by role. They're never resume bullets.

1. Show the exact text. Put it under a heading `Added YYYY-MM-DD`, unless an earlier append today already added that heading. Give each role its own subheading. If the user corrects a fact that's already in the doc, add the correction under a `Corrections` subheading instead of changing the old text. Change the text until the user approves it.
2. Find the end of the doc's body with `read_doc`: the start index of its last paragraph. Note the `revisionId` too.
3. Insert the text there per "Writing formatted text into a doc or tab" in the shared Drive rules, with `--index` set to that position. Pass `writeControl.requiredRevisionId` set to the revision you read, so that if the user edited the doc meanwhile, the write fails instead of landing in the wrong place. If it fails, re-read and try again. Never change or move anything already in the doc.
4. Spot-check with `read_doc`.
