# File Organizer

Single-file Python CLI that sorts a messy folder into category subfolders (Images, Videos, Documents, Code, Archives, ...).

## Usage

```bash
# preview the plan, move nothing
python3 organize.py ~/Downloads --dry-run

# actually organize
python3 organize.py ~/Downloads
```

Defaults to the current directory if no path is given.

## Behaviour

- Walks only the top level of the target folder (does not recurse).
- Skips hidden files, subfolders, and `organize.py` itself.
- Routes files by extension; unknown extensions go to `Other/`.
- On name collision, appends ` (1)`, ` (2)`, ... before the extension.
- `--dry-run` prints what would happen without touching anything.

## Categories

Images, Videos, Audio, Documents, Sheets, Slides, Archives, Code, Installers, Fonts, Torrents, Other.

Edit `CATEGORIES` in `organize.py` to add or move extensions.

## Why

Downloads folder rots fast. One command, sorted folder.

---

Built with [OPENCLAW](https://openclaw.ai) — Project #010, daily showcase series.
