# Resume template

Every resume this skill writes follows this layout. It is the single source of truth for the layout: the rules behind it
are in `../references/resume-guidelines.md`, sections 4 and 5.

Resumes are written as HTML and uploaded per "Creating a doc" in
`${CLAUDE_PLUGIN_ROOT}/shared/drive.md`, so Drive converts them to a native
Google Doc. Use only the tags below. The HTML carries structure only: fonts,
sizes, colors and spacing are applied afterwards by `${CLAUDE_PLUGIN_ROOT}/skills/resume-builder/scripts/style_resume.py`
(see "Styling" below).

## Layout

```html
<p><strong>Full Name</strong></p>
<p>City, ST | Open to remote | email@example.com | 555-555-0100</p>
<p><a href="https://www.linkedin.com/in/handle">linkedin.com/in/handle</a> | <a href="https://github.com/handle">github.com/handle</a></p>

<h2>Summary</h2>
<p>Headline: the target roles and the one thing that sets the user apart.</p>
<p>Two or three lines that back up the headline.</p>

<h2>Experience</h2>
<p><strong>Company</strong> | City, ST</p>
<p>One line on what the company does.</p>
<p><strong>Job Title</strong> | Mon YYYY - Mon YYYY</p>
<ul>
  <li>Verb, content and result, per the guidelines.</li>
</ul>
<p><strong>Earlier Job Title</strong> | Mon YYYY - Mon YYYY</p>
<ul>
  <li>Verb, content and result.</li>
</ul>

<h2>Skills</h2>
<p>Group: skill, skill, skill</p>

<h2>Projects</h2>
<p><strong>Project Name</strong> | <a href="https://github.com/handle/project">github.com/handle/project</a></p>
<ul>
  <li>What it does and what it proves.</li>
</ul>

<h2>Education</h2>
<p>Degree, School, YYYY</p>
```

## Rules

- Section order: Summary, Experience, Skills, Projects, Education. For a recent graduate, Education moves up to follow Summary.
- Projects is optional. Leave the whole section out when there's nothing to show.
- Experience is reverse-chronological. For several titles at one company, give each title its own title line under the company, newest first, and write the company line once.
- Through an acquisition, the company is written once, as `Acme Robotics (acquired by Globex, 2022)`, with every title under it.
- Contact details go on one line and links on the next, so neither wraps by accident. Write each link out as its URL, without , never as a word like "LinkedIn": parsers and printed copies keep only the visible text.
- The GitHub or portfolio link appears only when it shows real, current work. Leave it out otherwise.
- Dates are `Mon YYYY - Mon YYYY`, or `Mon YYYY - Present`.
- Bold appears only where the layout shows it. Never add `<em>`, colors, tables, columns, images or an `<h1>`.
- The company line, its description line and each title line are separate paragraphs, as shown. The styling script tells them apart by that order: a bold line followed by a plain line is a company, and any other bold line is a title.
- Skills is one line per group. The field file names the groups. Without one, use 2 to 4 groups.

## Styling

After the doc is created, style it: save its `read_doc` output to a file, run
`python3 ${CLAUDE_PLUGIN_ROOT}/skills/resume-builder/scripts/style_resume.py doc.json`, and pass the JSON it prints as the
`requests` of one `update_doc` call, with `writeControl.requiredRevisionId`
set to the revision you read. The script changes formatting only, never text.

The look, for reference: one font (Lato), a navy name and section headings
with a thin rule under each heading, the summary headline and skill group
labels in bold, and the part of each company or title line after ` | ` (place,
dates) in muted gray. Nothing is italic: Google Docs' PDF export drops the
spaces from italic text, which breaks parsing. To change the look, change the
script's constants, not the HTML.
