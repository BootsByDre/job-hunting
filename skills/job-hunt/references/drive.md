# job-hunt: Drive layout and the Meta doc

Read the shared rules first: `${CLAUDE_PLUGIN_ROOT}/shared/drive.md`. They
cover finding the root folder, finding or creating the employer folder,
creating docs, and writing formatted text into a tab. This file adds what is
specific to job-hunt.

## Layout

```
Job Applications/                 <- root
└── <Employer>/                   <- one folder per employer, common name only
    ├── Meta                      <- this skill writes it (tabs: Meta, Audit)
    └── Recruiter Questions       <- user-maintained; don't touch
```

## Scope

job-hunt may touch only the root folder, employer folders, and the Meta docs
it creates.

## Writing the Meta doc

Always create a new doc, following "Creating a doc" in the shared rules:

- `title`: `Meta`
- `parentId`: the employer folder's ID
- Section headings must be `<h2>`, with the template's text exactly.

## Adding the Audit tab

Use the Google Docs connector (`update_doc`) with the doc ID that
`create_file` returned:

1. **Name the first tab and add the Audit tab** in one `update_doc` call:
   ```json
   [
     {"updateDocumentTabProperties": {"tabProperties": {"tabId": "t.0", "title": "Meta"}, "fields": "title"}},
     {"addDocumentTab": {"tabProperties": {"title": "Audit"}}}
   ]
   ```
   The reply's `addDocumentTab.tabProperties.tabId` is the new tab's ID. If
   the first tab's ID isn't `t.0`, call `read_doc` to find it.
2. **Write the audit** into the new tab, following "Writing formatted text
   into a doc or tab" in the shared rules, with `--tab-id <audit tab id>`.
3. **Spot-check** with `read_doc`: the Audit tab's first heading is `Run`, and
   the Meta tab is unchanged.

If any step fails, leave the Meta doc as it is and report the error. Don't
delete the doc and start again. The Meta doc created in this run is the only
existing file job-hunt may edit, and only to add the Audit tab.
