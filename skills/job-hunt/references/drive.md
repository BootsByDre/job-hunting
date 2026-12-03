# Google Drive layout and operations

## Layout

```
Job Applications/                 <- root (ID in config.json)
└── <Employer>/                   <- one folder per employer, common name only
    ├── Meta                      <- this skill writes it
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

## Never

- Never trash, move, rename, or edit existing files.
- Never share a file or change its permissions.
