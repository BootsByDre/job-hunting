# Google Drive: shared rules and operations

Every skill in this plugin works inside the user's **Job Applications** folder
in Google Drive. This file covers the shared parts: finding that folder,
finding or creating employer folders, writing Google Docs, and the limits on
what a skill may touch. Each skill's own reference adds its layout and the docs
it writes.

## Layout

```
Job Applications/                 <- root
└── <Employer>/                   <- one folder per employer, common name only
    └── ...                       <- docs written by skills (see each skill's reference)
```

## Scope

Each skill lists the files and folders it may touch. Work only with those,
plus the root folder and employer folders. Don't list, open, or read any other
file or folder, even if a search or folder listing returns it.

## Finding the root folder

The folder ID set in the plugin's settings is:
`${user_config.job_applications_folder_id}`

1. If that value is a Drive ID (a long string of letters, digits, `-` and `_`), use it.
2. If it's empty or still looks like a placeholder, use the Drive connector's
   `search_files` with
   `title = 'Job Applications' and mimeType = 'application/vnd.google-apps.folder' and owner = 'me'`.
   If exactly one folder matches, use it, and suggest the user save its ID with
   `/plugin configure job-hunting`. If none match, or several do, ask the user.

## Employer folder

- Search for subfolders of the root only, using
  `parentId = '<root id>' and mimeType = 'application/vnd.google-apps.folder'`.
  Compare employer names case-insensitively, ignoring suffixes like Inc / LLC / Co.
- If there's no match, create the folder with `create_file`, using `title = <Employer>`,
  `contentMimeType = 'application/vnd.google-apps.folder'` and `parentId = <root id>`.

## Creating a doc

Render the content to simple HTML and upload it with `create_file`:

- `title`: the doc's name
- `parentId`: the folder it belongs in
- `contentMimeType`: `text/html`
- `textContent`: the HTML

Drive converts the HTML to a native Google Doc. Use only tags that convert
cleanly: `<h2>`, `<h3>`, `<p>`, `<ul>`/`<li>`, `<a href>`, `<strong>`,
`<em>`. Don't add an `<h1>` title, because the doc title already names it.

## Writing formatted text into a doc or tab

An HTML upload makes a one-tab doc. To write into a second tab, or into an
existing doc, use the **Google Docs** connector (`update_doc`). Don't compute
character positions by hand: the Docs API counts in UTF-16 units, which is
easy to get wrong. Use the shared converter instead:

1. Write the content, in the restricted Markdown the script accepts, to a file
   in your scratchpad directory.
2. Run:
   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/shared/scripts/md_to_docs.py" --tab-id <tab id> < content.md > requests.json
   ```
3. Apply the requests with one `update_doc` call whose `requests` is the
   contents of `requests.json`. Pass the JSON as it is; don't edit the positions.
4. Spot-check the result with `read_doc`.

The script's docstring lists the Markdown it accepts.

## Never

- Never move, rename, or edit a file the user made. The one exception is a
  change a skill's own reference names explicitly, made only after the user
  approves the exact change.
- A doc this plugin made may be edited during the run that created it. After
  that, rename or edit it only where a skill's own reference says so.
- Never trash anything. The user does that.
- Never share a file or change its permissions.
- If a write fails, leave what's there and report the error. Don't delete a
  doc and start again.
