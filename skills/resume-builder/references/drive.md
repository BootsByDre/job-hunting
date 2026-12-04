# resume-builder: Drive layout and docs

Read the shared rules first: `${CLAUDE_PLUGIN_ROOT}/shared/drive.md`. They
cover finding the root folder, creating docs, and what a skill may never do.
This file adds what is specific to resume-builder.

## Layout

```
Job Applications/                          <- root
└── Resume/                                <- created by this skill on first use
    ├── Current - Main Resume YYYY-MM-DD   <- the one to use
    └── Main Resume YYYY-MM-DD             <- earlier versions
```

## Versions

Each main-resume run writes a new doc and never edits an old one. The newest
doc's title starts with `Current - `, so it's obvious at a glance. The user
trashes old versions when they like.

To write a new version:

1. Create the doc per "Creating a doc" in the shared rules, with the HTML from
   `../templates/resume.md`. Title: `Current - Main Resume YYYY-MM-DD`.
   Parent: `Resume/`. If that title already exists today, add ` (2)`, ` (3)`
   and so on.
2. Style it, per "Styling" in `../templates/resume.md`.
3. Rename the previous `Current - ` doc to drop the prefix. This is the only
   rename this skill may make. If Drive refuses it, tell the user, so they can
   rename it themselves.

## Scope

resume-builder may:

- find or create the `Resume/` folder in the root, and list it;
- create docs in `Resume/`, and rename them as above;
- restyle a resume doc in `Resume/` in place, when the user asks, with the styling script. It changes formatting only, never text, so it needs no new version;
- read the user's own resume, when they give a Google Doc link to it on a first run;
- read the user's work-history doc, and append new facts to its end, as "Appending facts" in `../workflows/main-resume.md` describes. It may append only text the user approved word for word, and never changes or moves what's already there.

Nothing else. Besides the sources, it reads only the newest `Current - ` main
resume, to carry over its edits (guidelines, section 3), and the resume the
review workflow checks.
