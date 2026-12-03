# Google Drive layout and operations

## Layout

```
Job Applications/                 <- root (ID in config.json)
└── <Employer>/                   <- one folder per employer, common name only
    ├── Meta                      <- this skill writes it (tabs: Meta, Audit)
    └── Recruiter Questions       <- user-maintained; don't touch
```

## Scope

Work only with the items shown in the layout above: the root folder, employer
folders, and the Meta doc this skill creates. Don't list, open, or read any
other file or folder, even if a search or folder listing returns it.

## Finding the root folder

1. If `config.json` exists in this skill's directory, use its `job_applications_folder_id`.
2. Otherwise, use the Drive connector's `search_files` with
   `title = 'Job Applications' and mimeType = 'application/vnd.google-apps.folder' and owner = 'me'`.
   If exactly one folder matches, use it and suggest the user save its ID in `config.json`.
   If none or several match, ask the user.

## Employer folder

- Search for subfolders of the root only, using
  `parentId = '<root id>' and mimeType = 'application/vnd.google-apps.folder'`.
  Compare employer names case-insensitively, ignoring suffixes like Inc / LLC / Co.
- If there's no match, create the folder with `create_file`, using `title = <Employer>`,
  `contentMimeType = 'application/vnd.google-apps.folder'` and `parentId = <root id>`.

## Writing the Meta doc

Always create a new doc. Render the assembled Markdown to simple HTML and
upload it with `create_file`:

- `title`: `Meta`
- `parentId`: employer folder ID
- `contentMimeType`: `text/html`
- `textContent`: the HTML

Drive converts the HTML to a native Google Doc. Use only tags that convert
cleanly: `<h2>`, `<h3>`, `<p>`, `<ul>`/`<li>`, `<a href>`, `<strong>`,
`<em>`. Section headings must be `<h2>` with the template's text exactly.
Don't add an `<h1>` title, because the doc title already names it.

## Adding the Audit tab

HTML upload makes a one-tab doc. Add the Audit tab with the **Google Docs**
connector (`update_doc`), using the doc ID that `create_file` returned:

1. **Name the first tab and add the Audit tab** in one `update_doc` call:
   ```json
   [
     {"updateDocumentTabProperties": {"tabProperties": {"tabId": "t.0", "title": "Meta"}, "fields": "title"}},
     {"addDocumentTab": {"tabProperties": {"title": "Audit"}}}
   ]
   ```
   The reply's `addDocumentTab.tabProperties.tabId` is the new tab's ID. If
   the first tab's ID isn't `t.0`, call `read_doc` to find it.
2. **Convert the audit Markdown to requests.** Write the assembled audit to a
   file in your scratchpad directory, then run:
   ```bash
   python3 <skill dir>/scripts/md_to_docs.py --tab-id <audit tab id> < audit.md > audit-requests.json
   ```
3. **Apply them** with one `update_doc` call whose `requests` is the contents
   of `audit-requests.json`. Pass the JSON as it is; don't edit the positions.
4. **Spot-check** with `read_doc`: the Audit tab's first heading is `Run`, and
   the Meta tab is unchanged.

If any step fails, leave the Meta doc as it is and report the error. Don't
delete the doc and start again.

## Never

- Never trash, move, rename, or edit existing files. The only exception is the
  Meta doc you created in this run, which you may edit to add the Audit tab.
- Never share a file or change its permissions.
