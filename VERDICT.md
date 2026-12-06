READY

# 6708-lib — remove U+05BE inside «י־הודה» (otzaria-library)

- Branch: `fix/yehuda-maqaf-6708` on dudua99/otzaria-library
- Head SHA: `18f10965997bff7d542a92fbe52407812cc5233a` (one commit, author dudua99 <99@9900.co.il>, no AI attribution)
- Base: upstream main `cb17b2a59e92c3a69c6d0871b13bd0983e34e1f3`. Upstream has since moved 11 commits (to `f4cfc3c1`).
  It still holds exactly the same 82 occurrences, the branch merges cleanly (`git merge-tree`), and the merged tree
  has 0 occurrences. No rebase needed.

## Scope check (task step 1)
`git grep -n 'י־הודה'` over the whole upstream tree (all file types) = exactly the list in the task: 10 book files +
7 data files, 82 occurrences. Nothing extra. After the commit, `git grep 'י־הודה'` = 0 hits.

## Per-file proof (task step 2)
Byte-level check (`/tmp/w/proof.py`): base blob vs new file are walked together; the only allowed difference is a
missing `D6 BE` whose previous 2 bytes are «י» and next 8 bytes are «הודה». Every file passes, with size delta =
2 × occurrences. `git diff --word-diff=porcelain` = 82 × `-י־הודה` / `+יהודה`, nothing else.

| file | occurrences | bytes | check |
|---|---|---|---|
| `.github/data/locked_metadata.tsv` | 18 | 1363259 → 1363223 (−36) | OK |
| `Ben-YehudaToOtzaria/ספרים/אוצריא/ספרי מוסר/אחרונים/סוד קיומנו או המחנך.txt` | 2 | 305250 → 305246 (−4) | OK |
| `DictaToOtzaria/post_convert_fixes.tsv` | 12 | 317961 → 317937 (−24) | OK |
| `DictaToOtzaria/ערוך/ספרים/אוצריא/הלכה/מערכות ועניינים/למודי ד.txt` | 1 | 2118388 → 2118386 (−2) | OK |
| `DictaToOtzaria/ערוך/ספרים/אוצריא/הלכה/שולחן ערוך/מפרשים/קונטרס הספקות.txt` | 1 | 415669 → 415667 (−2) | OK |
| `DictaToOtzaria/ערוך/ספרים/אוצריא/תלמוד בבלי/אחרונים/ליקוטי מהריל/סדר נשים/ליקוטי מהריל על כתובות.txt` | 1 | 81676 → 81674 (−2) | OK |
| `DictaToOtzaria/ערוך/ספרים/אוצריא/תלמוד בבלי/אחרונים/ליקוטי מהריל/סדר נשים/ליקוטי מהריל על קידושין.txt` | 1 | 52427 → 52425 (−2) | OK |
| `DictaToOtzaria/ערוך/ספרים/אוצריא/תלמוד בבלי/אחרונים/שפת אמת/סדר זרעים/שפת אמת על ברכות.txt` | 1 | 53041 → 53039 (−2) | OK |
| `DictaToOtzaria/ערוך/ספרים/אוצריא/תלמוד בבלי/אחרונים/שפת אמת/סדר מועד/שפת אמת על עירובין.txt` | 1 | 396500 → 396498 (−2) | OK |
| `DictaToOtzaria/ערוך/ספרים/אוצריא/תלמוד בבלי/אחרונים/שפת אמת/סדר מועד/שפת אמת על פסחים.txt` | 1 | 1008165 → 1008163 (−2) | OK |
| `DictaToOtzaria/ערוך/ספרים/אוצריא/תלמוד בבלי/אחרונים/שפת אמת/סדר מועד/שפת אמת על שבת.txt` | 1 | 1691606 → 1691604 (−2) | OK |
| `DictaToOtzaria/ערוך/ספרים/אוצריא/תנך/אחרונים/ליקוטי מהריל על התורה.txt` | 1 | 659809 → 659807 (−2) | OK |
| `ForDB/all_metadata.json` | 10 | 1023050 → 1023030 (−20) | OK |
| `ForDB/sefaria_category_changes.csv` | 2 | 518466 → 518462 (−4) | OK |
| `all_metadata.json` | 11 | 12168953 → 12168931 (−22) | OK |
| `all_metadata_with_file_paths.json` | 9 | 13253188 → 13253170 (−18) | OK |
| `metadata.json` | 9 | 2690635 → 2690617 (−18) | OK |
| **total** | **82** | | **ALL_OK** |

- `סוד קיומנו או המחנך`: U+05BE count 154 → 152 (the other 152 maqafs untouched).
- `post_convert_fixes.tsv`: only `new` changed. `old` still has the ASCII `ר' י-הודה …` match key.
- Generated or not: the three heAuthors files (`ForDB/all_metadata.json`, `all_metadata.json`,
  `all_metadata_with_file_paths.json`) are NOT produced by any script in the repo. `check_author_mirrors.py` calls them
  hand-kept copies of `metadata.json` (`dicta-import.yml` only `git add`s what a converter wrote). So all four were
  edited consistently in the same commit.

## The three טבק rows (task question)
`post_convert_fixes.tsv` rows 2010 (ערך שי שס), 2214 and 2215 (תשורת שי מהדורא קמא and תנינא) had `new` =
`רבי שלמה י־הודה טבק`, but the books have `רבי שלמה יהודה טבק`. Reason: commit `37e2ff47` (ypl, 2026-10-28,
«דיקטה: 188 ספרים חדשים…») removed the maqaf on purpose («י־הודה טבק -> יהודה טבק (ערך שי ×5, תשורת שי ×2);
עודכנו שורות הנעילה התואמות») in the books, metadata.json and the lock rows. It missed these three tsv rows and two
heAuthors entries in the root `all_metadata.json`. So on upstream main `python3 post_convert_fixes.py --check
DictaToOtzaria` already FAILS on those three rows («התיקון לא מוחל בספר שבמאגר»). After this commit they pass
(9 → 6 problems; the remaining 6 are pre-existing and unrelated: 1305, 1306, 1572, 1775, 1918, 2028).

## Validators (task step 3)
| check | result |
|---|---|
| `check_locked_metadata.py` (full, local) | OK: 6946 locked values |
| `check_locked_metadata.py --git-rev HEAD --since upstream/main` (CI form) | OK: 10 changed books compared, 6946 values |
| `validate_fordb_book_names.py` | sefaria.org is blocked by the sandbox proxy, so the live fetch exits 2. With `SEFARIA_FETCH=0`, base (upstream main) and HEAD give **byte-identical** output (both exit 1 on Sefaria titles that are absent without the live list). No name change in this commit |
| `check_author_mirrors.py --base upstream/main` | 0 new differences |
| `post_convert_fixes.py --check DictaToOtzaria Ben-YehudaToOtzaria` | Dicta 9 → 6 problems (the 3 טבק rows fixed), Ben-Yehuda 0 |
| `split_long_lines.py --check-changed upstream/main` (validate-long-lines.yml) | 10 changed books, 0 to split |
| `validate_manual_links_refs.py --base upstream/main` | no link files changed |
| `.github/scripts` self-tests from validate-fordb-book-names.yml (11 modules) | 220 tests OK |
| repository-root `unittest discover` (python-tests.yml) | 91 tests OK |
| `fordb_archive.py build` (v41 ForDB, unchanged) | reproduces `a2500c01…` exactly |

## Build + delta (task step 4)
Inputs = release v41-20261126162443 `build_provenance.json`: sefaria `2026-11-26_17-15-45846886986-1` (archive sha
6c6a7adb… verified), otzaria `library-links-45855761113-1-b51a108cbb20` (asset sha 7aa72f6b… verified), fordb
`fordb-sha256-a2500c01…` (verified), SeforimLibrary at source_commit `adb91b287dc6`.

- v1 = those inputs unchanged.
- v2 = the same inputs with the change applied at the PACKAGED paths: the 10 books under `אוצריא/…` and
  `metadata.json` in the extracted otzaria zip. Their sha256 entries in `files_manifest.json` were updated (the
  generator's touched-book detection reads them). ForDB `all_metadata.json` and `sefaria_category_changes.csv` were
  changed and the zip rebuilt with `fordb_archive.py build`, giving sha `07474011265f0b0c8a7ba72c172df96f7128232851dbc159685390ccdb9a7c24`.
  v2 was seeded with v1's buildstate.
- Both compressed (`compressLineContent`: 1 dictionary, same dictionary hash, 0 plain rows, 7,934,869 frames each).
  Then `producePatchAndVerify -PfromVersion=1 -PtoVersion=2 -PmaxDeltaUncompressedRatio=1000`:
  **✅ Patch apply verified: target hash matches new (daacf667ade79de79feae606fbf2fa70ff9543014709a6f0c16b5c3f0ae6dafe)**.
  patch.db = 618,496 B, sha256 3e32e0b3….

### Delta rows (upserts=55, deletes=43). Every row is explained; nothing else changed.
| table | upsert | delete | rows |
|---|---|---|---|
| author | 4 | 4 | names without the maqaf. `author.name` is the key, so the 4 get new ids: 431→1194 נג'אר, 753→1195 הלר, 1091→1196 מזקילקוב, 1118→1197 אלתר מגור |
| book_author | 9 | 9 | books 5908, 6372, 7660, 7661, 7816, 7817, 7818, 7819, 8149 move to the new author ids |
| line | 10 | 10 | the 10 changed lines (line 2 of the 9 Dicta books; line 544 of book 6754). Line ids are keyed by content hash, so each gets a new id (7934870–7934879). Same bookId/lineIndex/heRef/tocEntryId; charCount −1 (−2 for 6754) |
| line_content | 10 | 10 | same 10 lines, old text → text without the maqaf |
| line_toc | 10 | 10 | same 10 lines; tocEntryId unchanged, only the lineId follows |
| book | 10 | 0 | only `contentHash` of the 10 books (5908, 6372, 6754, 7660, 7661, 7816, 7817, 7818, 7819, 8149) |
| category | 1 | 0 | id 1666 «ליקוטי מהריל»: heDesc + heShortDesc |
| schema_meta | 1 | 0 | db_version 1 → 2 |

No other table changed: no links, toc text, search/acronym, notes, divine names or any other book. There are no
search/title rows in seforim.db that hold these strings: v1 had no other occurrence (scanned: author, line_content,
category, book title/heRef/desc, tocText).

### Durations (4 cores / 15 GB RAM sandbox)
- v1 `generateSeforimDb`: 16,169 s (4 h 29 m)
- v2 `generateSeforimDb`: 17,747 s (4 h 56 m)
- `compressLineContent` × 2: 4,413 s (44 m + 29 m)
- `producePatchAndVerify`: 1,254 s (18 m 40 s)

### Sandbox adaptations (local only, nothing committed; they apply to v1 and v2 alike, so they cannot appear in the delta)
- Google Maven (dl.google.com) is blocked. The Android KMP target of `core`/`dao` was dropped locally, and core's
  compileOnly `compose.runtime` was replaced by a stub `androidx.compose.runtime.Stable` annotation (marker only).
  The generator runs on the JVM target.
- The GitHub API for repos outside the session is blocked. `:packaging:downloadLexicalDb` was skipped with `-x`: it
  only feeds packaging, and the delta workflow deletes `lexical.db` anyway. `acronymizer.db` was built from
  Otzaria/SeforimAcronymizer `data/acronymizer.sql` at `2645665` (the last commit before the v41 build) with its own
  `scripts/build-db.sh`; sha 9154b839…. The same file was used for v1 and v2.
- 15 GB RAM: `appendOtzariaLines`/`appendOtzariaLinks` are hard-wired to `:memory:`, and the whole DB in native
  SQLite memory was OOM-killed twice (13 GB RSS). Locally they were made to honour `-PinMemoryDb=false` (the
  generator's own disk-backed candidate path). Generator heap was 5g for v1 and 8g for v2: the seeded buildstate
  needs more heap, and heap size does not change the output.
- textimages.sefaria.org is blocked, so 5 images of `mishnat_eretz_yisrael_preface` were not embedded, identically in
  v1 and v2.
