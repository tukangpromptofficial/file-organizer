# Project #010 — File Organizer

## Hook (3s)
"Folder Downloads lo isi 500 file campur aduk. OPENCLAW bikin script Python, langsung jalanin, beres."

## Beat-by-beat (TikTok 30-45s)

1. **Face camera (3s)** — "Folder Downloads gw kek kapal pecah. Liat nih." (buka Finder, scroll cepet ke folder berantakan)
2. **Prompt OPENCLAW (4s)** — "One prompt: bikin Python file organizer, sort by tipe — image, video, doc, code, archive. Dry-run mode juga."
3. **Show code spawn (4s)** — Cut ke editor, `organize.py` muncul. Single file, classification dict di atas, fungsi `organize()`, CLI argparse.
4. **Dry-run demo (6s)** — Terminal: `python3 organize.py ~/Downloads --dry-run`. Output scroll: `[Images] would move: foo.jpg -> Images/foo.jpg` dst. "Liat dulu, gak langsung mindahin."
5. **Live run (8s)** — `python3 organize.py ~/Downloads`. Split-screen: terminal output sambil Finder window keliatan folder Downloads otomatis ke-sort jadi Images/, Videos/, Documents/, Code/, Archives/, Other/.
6. **Summary (3s)** — Terminal print: "summary: 142 files sorted — Images 60, Documents 30, Code 25, ...". Tampilin angka.
7. **Outro (4s)** — "Chatbot lain kasih kode, lo masih copy-paste. OPENCLAW jalanin di mesin lo. Code di repo, link di bio."

## Caption
> Folder Downloads berantakan? OPENCLAW bikin Python script, langsung sort.
> One file, dry-run mode, no deps. Demo di folder beneran.
> Chatbot lain kasih kode. OPENCLAW jalanin sampe beres.
> Repo di komen. #openclaw #buildinpublic #python

## Tech specs
- **Stack:** Python 3 (stdlib only, no deps)
- **File:** `organize.py` (~85 lines)
- **Features:** 12 categories, dry-run, collision handling (` (1)`, ` (2)`...), skip hidden + subdirs + self.
- **Smoke test:** 8-file fixture (jpg, pdf, mp4, mp3, zip, py, xyz, "weird name.png") — all routed correctly, live run created Archives/Audio/Code/Documents/Images/Other/Videos.
- **Run:** `cd projects/Project-010 && python3 organize.py <folder> [--dry-run]`

## Variety note
Habis 3-4 hari proyek web/server (DrawSync, CryptoPulse, real-time chat). Hari ini balik ke automation klasik — Python CLI, no server, no port. Demo visual via Finder before/after.
