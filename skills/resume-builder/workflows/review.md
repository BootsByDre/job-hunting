# Workflow: review

Check a resume and report what to fix. Review reads; it never edits.

## Input

The resume to check, as one of:

- a Google Doc link;
- nothing, meaning the current main resume in `Resume/`.

Also read the sources (guidelines, section 3), so that claims can be traced.
Find them as in step 1 of `main-resume.md`: the work-history doc from the
plugin's settings or the user, and the LinkedIn PDF if there is one.

## Checks

Go through each check and record pass or fail, with the line it applies to.

1. **Traceable.** Every claim matches a fact in the sources. A claim with no match fails, even if it's probably true.
2. **Nothing invented.** No number, tool, title or keyword that the sources don't back up.
3. **Template.** Section order, headings, title lines and dates match `../templates/resume.md`. One column, no tables, no images.
4. **Formatting.** Bold only where guidelines section 5 allows it, and nothing italic. If the doc looks unstyled, or the user asks, offer to restyle it in place (`../references/drive.md`).
5. **Length.** Within the rule in guidelines section 5. Estimate at about 500 words a page, and say it's an estimate.
6. **Bullets.** Results, not duties. Quantified where the sources have a number. The user's own actions, not "we". Credit goes to whoever built it, and scope isn't inflated (guidelines, section 6).
7. **Voice.** No em dashes, no buzzwords or filler, no line the user wouldn't say out loud.
8. **AI.** Tools are proven by a result, not listed by name.
9. **Consistent.** Titles and dates match the sources. If only the work-history doc was used, remind the user to check them against LinkedIn.

## Report

List the failures first, each with a suggested fix that uses only facts from
the sources. Then a one-line count of what passed. If there are fixes, offer to
run the main-resume workflow again.
